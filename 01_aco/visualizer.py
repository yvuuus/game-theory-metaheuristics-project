"""Animation Pygame — ACO sur TSP.

Lance une visualisation interactive :
  - Fourmis qui bougent sur la carte
  - Phéromones matérialisées par l'épaisseur des arêtes
  - Meilleur tour affiché en rouge
  - Panneau de contrôle : pause, vitesse, choix d'instance, choix d'algo

Usage :
  python visualizer.py
  python visualizer.py berlin52.tsp
  python visualizer.py --demo
"""
import argparse, sys, math, threading, time, collections
import numpy as np
import pygame

from tsplib import read_tsplib, distance_matrix, OPTIMA
from aco import ACO, ProportionalRule
from game import CongestionRule

# ─────────────────────────── Palette ───────────────────────────
BG          = (15,  15,  25)
CITY_COL    = (220, 220, 255)
BEST_COL    = (255,  60,  60)
PHEROMONE   = (80,  180,  80)
ANT_COL     = (255, 210,  50)
ANT_BODY    = (180, 120,  10)
UI_BG       = (25,  25,  40)
UI_TEXT     = (200, 200, 230)
BTN_ON      = (50,  180,  50)
BTN_OFF     = (120,  40,  40)
BTN_IDLE    = (60,   60,  90)
WHITE       = (255, 255, 255)

WIN_W, WIN_H = 1100, 720
MAP_W        = 780
PANEL_X      = MAP_W + 10
PANEL_W      = WIN_W - PANEL_X - 5

BENCHMARKS = [("berlin52", "berlin52.tsp"),
              ("eil76",    "eil76.tsp"),
              ("kroA100",  "kroA100.tsp")]


# ─────────────────────────── Utilitaires ────────────────────────
def normalize_coords(coords, margin=40, w=MAP_W, h=WIN_H):
    mn, mx = coords.min(0), coords.max(0)
    scale = min((w - 2*margin) / (mx[0]-mn[0]+1e-9),
                (h - 2*margin) / (mx[1]-mn[1]+1e-9))
    pts = (coords - mn) * scale + margin
    pts[:, 1] = h - pts[:, 1]   # axe Y inversé
    return pts.astype(int)


def lerp_color(a, b, t):
    return tuple(int(a[i] + (b[i]-a[i]) * t) for i in range(3))


def draw_rounded_rect(surf, color, rect, r=8):
    pygame.draw.rect(surf, color, rect, border_radius=r)


def button(surf, font, rect, label, active=False, hover=False):
    col = BTN_ON if active else (lerp_color(BTN_IDLE, WHITE, 0.15) if hover else BTN_IDLE)
    draw_rounded_rect(surf, col, rect)
    pygame.draw.rect(surf, WHITE, rect, 1, border_radius=8)
    t = font.render(label, True, WHITE)
    surf.blit(t, t.get_rect(center=rect.center))


# ─────────────────────────── Classe Ant ─────────────────────────
class Ant:
    """Représentation visuelle d'une fourmi."""
    def __init__(self, pos, size=7):
        self.pos  = np.array(pos, dtype=float)
        self.target = np.array(pos, dtype=float)
        self.size = size
        self.angle = 0.0
        self.trail = collections.deque(maxlen=12)

    def update(self, speed=4.0):
        d = self.target - self.pos
        dist = np.linalg.norm(d)
        if dist < speed:
            self.pos = self.target.copy()
        else:
            self.pos += d / dist * speed
        self.trail.append(tuple(self.pos.astype(int)))
        if dist > 1:
            self.angle = math.degrees(math.atan2(-d[1], d[0]))

    def draw(self, surf):
        # Trainée
        for i, p in enumerate(self.trail):
            alpha = int(80 * i / len(self.trail))
            s = max(1, int(self.size * 0.4 * i / len(self.trail)))
            pygame.draw.circle(surf, (*ANT_BODY[:3], alpha), p, s)

        x, y = int(self.pos[0]), int(self.pos[1])
        s = self.size
        # Corps (ellipse simulée par deux cercles)
        pygame.draw.circle(surf, ANT_BODY, (x, y), s)
        pygame.draw.circle(surf, ANT_COL,  (x, y), s - 2)

        # Tête
        rad = math.radians(self.angle)
        hx = int(x + math.cos(rad) * s * 1.6)
        hy = int(y - math.sin(rad) * s * 1.6)
        pygame.draw.circle(surf, ANT_BODY, (hx, hy), max(2, s - 2))
        pygame.draw.circle(surf, ANT_COL,  (hx, hy), max(1, s - 3))

        # Antennes
        for sign in (-1, 1):
            a2 = math.radians(self.angle + sign * 30)
            ax = int(hx + math.cos(a2) * s * 1.4)
            ay = int(hy - math.sin(a2) * s * 1.4)
            pygame.draw.line(surf, ANT_COL, (hx, hy), (ax, ay), 1)

        # Pattes (3 de chaque côté)
        for i in range(3):
            for sign in (-1, 1):
                a3 = math.radians(self.angle + 90 + sign * 20 + i * 15)
                lx = int(x + math.cos(math.radians(self.angle + 90)) * sign * s * 0.6)
                ly = int(y - math.sin(math.radians(self.angle + 90)) * sign * s * 0.6)
                ex = int(lx + math.cos(a3) * s * 1.2)
                ey = int(ly - math.sin(a3) * s * 1.2)
                pygame.draw.line(surf, ANT_COL, (lx, ly), (ex, ey), 1)


# ─────────────────────────── ACO thread ─────────────────────────
class ACOThread(threading.Thread):
    """Lance l'ACO en arrière-plan et partage les données avec le rendu."""
    def __init__(self, dist, coords_px, rule_cls, n_ants=15, iters=500):
        super().__init__(daemon=True)
        self.dist      = dist
        self.coords_px = coords_px
        self.rule_cls  = rule_cls
        self.n_ants    = n_ants
        self.iters     = iters
        self.lock      = threading.Lock()

        # Données partagées (lecture par le thread principal)
        self.ant_positions = [coords_px[0].tolist()] * n_ants
        self.ant_targets   = [coords_px[0].tolist()] * n_ants
        self.tau           = None
        self.best_tour     = None
        self.best_len      = float("inf")
        self.iteration     = 0
        self.history_best  = []
        self.running       = True
        self.paused        = False
        self.speed_ms      = 50     # pause entre itérations (ms)
        self.done          = False

    def run(self):
        n    = len(self.dist)
        aco  = ACO(self.dist, m=self.n_ants, rule=self.rule_cls(), seed=42)
        tau  = np.full((n, n), aco.tau0)

        for it in range(self.iters):
            while self.paused and self.running:
                time.sleep(0.05)
            if not self.running:
                break

            tours, _ = aco._build_tours(tau)
            from tsplib import tour_lengths
            lens = tour_lengths(self.dist, tours)
            best_i = int(lens.argmin())

            # Mise à jour phéromones
            tau *= (1.0 - aco.rho)
            nxt = np.roll(tours, -1, axis=1)
            dep = np.repeat(aco.q / lens, n)
            np.add.at(tau, (tours.ravel(), nxt.ravel()), dep)
            np.add.at(tau, (nxt.ravel(), tours.ravel()), dep)

            # Partage des données
            with self.lock:
                self.tau       = tau.copy()
                self.iteration = it + 1
                # Positions des fourmis (ville courante à chaque step)
                # On prend la ville à mi-tour (step n//2) pour l'animation
                mid = min(n // 2, tours.shape[1] - 1)
                self.ant_positions = [self.coords_px[tours[k, mid]].tolist()
                                      for k in range(self.n_ants)]
                self.ant_targets   = [self.coords_px[tours[k, min(mid+1, n-1)]].tolist()
                                      for k in range(self.n_ants)]
                if float(lens[best_i]) < self.best_len:
                    self.best_len  = float(lens[best_i])
                    self.best_tour = tours[best_i].copy()
                self.history_best.append(self.best_len)

            time.sleep(self.speed_ms / 1000.0)

        self.done = True


# ─────────────────────────── App principale ─────────────────────
def run_app(dist, coords, inst_name, rule_cls, n_ants=15, n_iters=400):
    pygame.init()
    screen = pygame.display.set_mode((WIN_W, WIN_H))
    pygame.display.set_caption(f"ACO — {inst_name}")
    clock  = pygame.time.Clock()

    font_big  = pygame.font.SysFont("segoeui", 18, bold=True)
    font_med  = pygame.font.SysFont("segoeui", 14)
    font_sm   = pygame.font.SysFont("segoeui", 12)

    coords_px = normalize_coords(coords)
    n         = len(coords_px)

    # Lancer le thread ACO
    aco_th = ACOThread(dist, coords_px, rule_cls, n_ants=n_ants, iters=n_iters)
    aco_th.start()

    # Fourmis visuelles
    ants = [Ant(coords_px[0].tolist(), size=6) for _ in range(n_ants)]

    # Map surface (fond fixe)
    map_surf = pygame.Surface((MAP_W, WIN_H))

    # Boutons
    btn_pause  = pygame.Rect(PANEL_X, 320, PANEL_W, 36)
    btn_faster = pygame.Rect(PANEL_X, 365, PANEL_W//2 - 2, 32)
    btn_slower = pygame.Rect(PANEL_X + PANEL_W//2 + 2, 365, PANEL_W//2 - 2, 32)
    btn_reset  = pygame.Rect(PANEL_X, 406, PANEL_W, 32)

    running = True
    frame   = 0

    while running:
        mx, my = pygame.mouse.get_pos()
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                running = False
            elif ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE:
                    running = False
                elif ev.key == pygame.K_SPACE:
                    aco_th.paused = not aco_th.paused
                elif ev.key == pygame.K_RIGHT:
                    aco_th.speed_ms = max(10, aco_th.speed_ms - 20)
                elif ev.key == pygame.K_LEFT:
                    aco_th.speed_ms = min(500, aco_th.speed_ms + 20)
            elif ev.type == pygame.MOUSEBUTTONDOWN:
                if btn_pause.collidepoint(mx, my):
                    aco_th.paused = not aco_th.paused
                elif btn_faster.collidepoint(mx, my):
                    aco_th.speed_ms = max(10, aco_th.speed_ms - 20)
                elif btn_slower.collidepoint(mx, my):
                    aco_th.speed_ms = min(500, aco_th.speed_ms + 20)
                elif btn_reset.collidepoint(mx, my):
                    aco_th.running = False
                    aco_th.join(timeout=1)
                    aco_th = ACOThread(dist, coords_px, rule_cls,
                                       n_ants=n_ants, iters=n_iters)
                    aco_th.start()
                    ants = [Ant(coords_px[0].tolist(), size=6) for _ in range(n_ants)]

        # Snapshot thread-safe
        with aco_th.lock:
            tau        = aco_th.tau
            best_tour  = aco_th.best_tour
            best_len   = aco_th.best_len
            iteration  = aco_th.iteration
            pos_list   = list(aco_th.ant_positions)
            tgt_list   = list(aco_th.ant_targets)
            hist       = list(aco_th.history_best)
            done       = aco_th.done

        # ── Mettre à jour les fourmis ──
        for i, ant in enumerate(ants):
            if i < len(pos_list):
                ant.target = np.array(tgt_list[i], dtype=float)
            ant.update(speed=5 + frame % 2)   # petit jitter pour l'animation

        # ── Dessin carte ──
        map_surf.fill(BG)

        # Phéromones (arêtes)
        if tau is not None:
            tau_norm = tau / (tau.max() + 1e-9)
            for i in range(n):
                for j in range(i + 1, n):
                    t = float(tau_norm[i, j])
                    if t < 0.05:
                        continue
                    alpha = int(40 + 180 * t)
                    w     = max(1, int(1 + 5 * t))
                    col   = lerp_color((20, 60, 20), PHEROMONE, t)
                    pygame.draw.line(map_surf, (*col, alpha),
                                     coords_px[i], coords_px[j], w)

        # Meilleur tour
        if best_tour is not None:
            pts = [coords_px[c] for c in best_tour] + [coords_px[best_tour[0]]]
            pygame.draw.lines(map_surf, BEST_COL, False, pts, 2)

        # Villes
        for i, (cx, cy) in enumerate(coords_px):
            pygame.draw.circle(map_surf, CITY_COL, (cx, cy), 5)
            pygame.draw.circle(map_surf, BG, (cx, cy), 3)

        # Fourmis
        for ant in ants:
            ant.draw(map_surf)

        screen.blit(map_surf, (0, 0))

        # ── Panneau droit ──
        pygame.draw.rect(screen, UI_BG, (PANEL_X - 5, 0, PANEL_W + 10, WIN_H))

        y = 15
        def txt(label, fnt=font_med, col=UI_TEXT):
            nonlocal y
            screen.blit(fnt.render(label, True, col), (PANEL_X, y))
            y += fnt.get_linesize() + 2

        txt("🐜  ACO Visualizer", font_big, WHITE)
        y += 4
        pygame.draw.line(screen, (80, 80, 120), (PANEL_X, y), (WIN_W - 5, y)); y += 8

        txt(f"Instance : {inst_name}")
        txt(f"Villes   : {n}")
        txt(f"Fourmis  : {n_ants}")
        txt(f"Itération: {iteration} / {n_iters}")
        opt = OPTIMA.get(inst_name)
        txt(f"Meilleur : {best_len:.0f}")
        if opt:
            gap = 100*(best_len - opt)/opt
            col = (100, 220, 100) if gap < 2 else (220, 150, 50) if gap < 5 else (220, 80, 80)
            txt(f"Optimum  : {opt}  ({gap:+.2f}%)", col=col)
        txt(f"Vitesse  : {max(1, 101 - aco_th.speed_ms//5)}/100")
        if done:
            txt("★ Terminé !", col=(100, 255, 100))
        elif aco_th.paused:
            txt("⏸ Pause", col=(255, 200, 50))
        else:
            txt("▶ En cours...", col=(100, 255, 100))

        y += 10
        pygame.draw.line(screen, (80, 80, 120), (PANEL_X, y), (WIN_W - 5, y)); y += 8
        txt("Légende :", font_sm)
        pygame.draw.line(screen, BEST_COL, (PANEL_X, y+6), (PANEL_X+22, y+6), 2)
        screen.blit(font_sm.render("Meilleur tour", True, UI_TEXT), (PANEL_X+26, y))
        y += 18
        pygame.draw.line(screen, PHEROMONE, (PANEL_X, y+6), (PANEL_X+22, y+6), 3)
        screen.blit(font_sm.render("Phéromones", True, UI_TEXT), (PANEL_X+26, y))
        y += 18
        pygame.draw.circle(screen, ANT_COL, (PANEL_X+10, y+6), 6)
        screen.blit(font_sm.render("Fourmi", True, UI_TEXT), (PANEL_X+26, y))
        y += 25

        # Mini graphe convergence
        pygame.draw.line(screen, (80, 80, 120), (PANEL_X, y), (WIN_W - 5, y)); y += 6
        txt("Convergence :", font_sm)
        gh = 90; gw = PANEL_W - 4
        graph_rect = pygame.Rect(PANEL_X, y, gw, gh)
        pygame.draw.rect(screen, (20, 20, 35), graph_rect)
        if len(hist) >= 2:
            mn, mx2 = min(hist), max(hist)
            rng = mx2 - mn if mx2 > mn else 1
            pts2 = []
            for idx, v in enumerate(hist):
                px2 = PANEL_X + int(idx / max(1, len(hist)-1) * gw)
                py2 = y + gh - int((v - mn) / rng * (gh - 4)) - 2
                pts2.append((px2, py2))
            if len(pts2) >= 2:
                pygame.draw.lines(screen, BEST_COL, False, pts2, 1)
            if opt:
                oy = y + gh - int((opt - mn) / rng * (gh - 4)) - 2
                if y <= oy <= y + gh:
                    pygame.draw.line(screen, (100, 255, 100),
                                     (PANEL_X, oy), (PANEL_X + gw, oy), 1)
        pygame.draw.rect(screen, (80, 80, 120), graph_rect, 1)
        y += gh + 6

        # Boutons
        hover_p = btn_pause.collidepoint(mx, my)
        button(screen, font_med, btn_pause,
               "⏸ Pause" if not aco_th.paused else "▶ Reprendre",
               active=aco_th.paused, hover=hover_p)
        button(screen, font_sm, btn_faster, "⬡ Plus vite [→]",
               hover=btn_faster.collidepoint(mx, my))
        button(screen, font_sm, btn_slower, "⬡ Plus lent [←]",
               hover=btn_slower.collidepoint(mx, my))
        button(screen, font_sm, btn_reset, "↺ Recommencer",
               hover=btn_reset.collidepoint(mx, my))

        y = WIN_H - 55
        txt("Contrôles :", font_sm)
        txt("ESPACE=pause  ←/→=vitesse  ESC=quitter", font_sm, (140, 140, 180))

        pygame.display.flip()
        clock.tick(60)
        frame += 1

    aco_th.running = False
    pygame.quit()


# ─────────────────────────── Menu de sélection ──────────────────
def menu_screen(screen, font_big, font_med, font_sm, instances_ok):
    """Écran de sélection d'instance et d'algo avant l'animation."""
    clock = pygame.time.Clock()
    sel_inst = 0
    sel_algo = 0
    algos = [("AS Classique", ProportionalRule),
             ("AS + Congestion", lambda: CongestionRule(lam=1.0, temp=1.0))]
    n_ants_opts = [10, 15, 20, 30]
    sel_ants = 1

    btn_start = pygame.Rect(WIN_W//2 - 100, 530, 200, 44)

    while True:
        mx, my = pygame.mouse.get_pos()
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
                pygame.quit(); sys.exit()
            elif ev.type == pygame.MOUSEBUTTONDOWN:
                if btn_start.collidepoint(mx, my) and instances_ok:
                    return instances_ok[sel_inst], algos[sel_algo][1], n_ants_opts[sel_ants]
                # Instances
                for idx in range(len(instances_ok)):
                    r = pygame.Rect(WIN_W//2 - 160, 160 + idx*44, 320, 36)
                    if r.collidepoint(mx, my):
                        sel_inst = idx
                # Algos
                for idx in range(len(algos)):
                    r = pygame.Rect(WIN_W//2 - 160, 350 + idx*44, 320, 36)
                    if r.collidepoint(mx, my):
                        sel_algo = idx
                # Nb fourmis
                for idx in range(len(n_ants_opts)):
                    r = pygame.Rect(WIN_W//2 - 160 + idx*86, 460, 76, 32)
                    if r.collidepoint(mx, my):
                        sel_ants = idx

        screen.fill(BG)

        # Titre
        t = font_big.render("🐜  ACO — Sélection", True, WHITE)
        screen.blit(t, t.get_rect(centerx=WIN_W//2, y=60))
        t2 = font_sm.render("Algorithme de Colonie de Fourmis — TSP", True, (150, 150, 200))
        screen.blit(t2, t2.get_rect(centerx=WIN_W//2, y=95))

        pygame.draw.line(screen, (80, 80, 120), (WIN_W//2-200, 125), (WIN_W//2+200, 125), 1)

        # Instances
        t3 = font_med.render("Instance :", True, UI_TEXT)
        screen.blit(t3, t3.get_rect(centerx=WIN_W//2, y=130))
        for idx, (name, _, _) in enumerate(instances_ok):
            r = pygame.Rect(WIN_W//2 - 160, 160 + idx*44, 320, 36)
            draw_rounded_rect(screen, BTN_ON if idx == sel_inst else BTN_IDLE, r)
            pygame.draw.rect(screen, WHITE, r, 1, border_radius=8)
            opt = OPTIMA.get(name, "?")
            lbl = font_med.render(f"{name}  (opt={opt})", True, WHITE)
            screen.blit(lbl, lbl.get_rect(center=r.center))

        # Algos
        t4 = font_med.render("Algorithme :", True, UI_TEXT)
        screen.blit(t4, t4.get_rect(centerx=WIN_W//2, y=320))
        for idx, (aname, _) in enumerate(algos):
            r = pygame.Rect(WIN_W//2 - 160, 350 + idx*44, 320, 36)
            draw_rounded_rect(screen, BTN_ON if idx == sel_algo else BTN_IDLE, r)
            pygame.draw.rect(screen, WHITE, r, 1, border_radius=8)
            lbl = font_med.render(aname, True, WHITE)
            screen.blit(lbl, lbl.get_rect(center=r.center))

        # Nb fourmis
        t5 = font_med.render("Nombre de fourmis :", True, UI_TEXT)
        screen.blit(t5, t5.get_rect(centerx=WIN_W//2, y=432))
        for idx, v in enumerate(n_ants_opts):
            r = pygame.Rect(WIN_W//2 - 160 + idx*86, 460, 76, 32)
            draw_rounded_rect(screen, BTN_ON if idx == sel_ants else BTN_IDLE, r)
            pygame.draw.rect(screen, WHITE, r, 1, border_radius=8)
            lbl = font_sm.render(str(v), True, WHITE)
            screen.blit(lbl, lbl.get_rect(center=r.center))

        # Bouton démarrer
        draw_rounded_rect(screen, (30, 140, 60) if instances_ok else (80, 80, 80), btn_start)
        pygame.draw.rect(screen, WHITE, btn_start, 1, border_radius=10)
        lbl = font_big.render("▶  Lancer l'animation", True, WHITE)
        screen.blit(lbl, lbl.get_rect(center=btn_start.center))

        if not instances_ok:
            warn = font_sm.render("Aucun fichier .tsp trouvé dans le dossier !", True, (255, 100, 100))
            screen.blit(warn, warn.get_rect(centerx=WIN_W//2, y=590))

        pygame.display.flip()
        clock.tick(60)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--demo",  action="store_true")
    ap.add_argument("--iters", type=int, default=400)
    a = ap.parse_args()

    pygame.init()
    screen   = pygame.display.set_mode((WIN_W, WIN_H))
    font_big = pygame.font.SysFont("segoeui", 20, bold=True)
    font_med = pygame.font.SysFont("segoeui", 15)
    font_sm  = pygame.font.SysFont("segoeui", 12)

    # Chargement des instances
    instances_ok = []
    if a.demo:
        rng = np.random.default_rng(1)
        c   = rng.random((30, 2)) * 100
        instances_ok.append(("demo30", c, distance_matrix(c)))
    elif a.files:
        for f in a.files:
            name, coords = read_tsplib(f)
            instances_ok.append((name, coords, distance_matrix(coords)))
    else:
        for name, path in BENCHMARKS:
            try:
                _, coords = read_tsplib(path)
                instances_ok.append((name, coords, distance_matrix(coords)))
            except FileNotFoundError:
                pass
        if not instances_ok:
            rng = np.random.default_rng(1)
            c   = rng.random((30, 2)) * 100
            instances_ok.append(("demo30", c, distance_matrix(c)))

    # Menu de sélection
    result = menu_screen(screen, font_big, font_med, font_sm, instances_ok)
    (inst_name, coords, dist), rule_cls, n_ants = result

    pygame.display.set_caption(f"ACO — {inst_name}")
    run_app(dist, coords, inst_name, rule_cls, n_ants=n_ants, n_iters=a.iters)


if __name__ == "__main__":
    main()