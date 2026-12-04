# 🐜 Projet ACO — Algorithme de Colonie de Fourmis (TSP)

> **Note.** The final ACO results used in the comparison are in `rerun_50k/` (50,000 evaluations, 30 runs, see the repository [README](../README.md) and [`report/final_report.pdf`](../report/final_report.pdf)). The figures in the tables of this README come from the project's earlier experiments.


> Projet IVM2 — 2026  
> Partie **ACO** : implémentation de l'Ant System classique et de sa variante avec jeu de congestion,  
> appliqués au Problème du Voyageur de Commerce (TSP) sur des benchmarks TSPLIB.

---

## 📁 Structure du projet

```
PROJETtd ACO/
│
├── 📄 README.md                  ← ce fichier
├── 📄 (énoncé du projet : ../docs/assignment/Projet_IVM2_2026.pdf)
│
├── 🐍 tsplib.py                  ← lecture des fichiers .tsp + utilitaires
├── 🐍 aco.py                     ← cœur de l'algorithme ACO (Ant System)
├── 🐍 game.py                    ← variante : règle de congestion (théorie des jeux)
├── 🐍 experiments.py             ← lance les expériences sur les benchmarks
├── 🐍 plot_results.py            ← génère toutes les courbes d'analyse
├── 🐍 visualizer.py              ← animation pygame interactive avec fourmis
│
├── 🗺️ berlin52.tsp               ← benchmark : 52 villes, optimum = 7542
├── 🗺️ eil76.tsp                  ← benchmark : 76 villes, optimum = 538
├── 🗺️ kroA100.tsp                ← benchmark : 100 villes, optimum = 21282
│
├── 📊 results.csv                ← tableau de résultats (généré par experiments.py)
├── 📦 histories.pkl              ← historiques complets des runs (généré par experiments.py)
│
└── 📂 plots/                     ← courbes générées par plot_results.py
    ├── convergence.png
    ├── gap_boxplot.png
    ├── congestion_entropy.png
    ├── diversity.png
    └── scalability.png
```

---

## 🐍 Description des fichiers Python

### `tsplib.py` — Utilitaires TSPLIB
Lecture et préparation des données TSP.

| Fonction | Rôle |
|---|---|
| `read_tsplib(path)` | Lit un fichier `.tsp` (format EUC_2D), retourne `(nom, coordonnées)` |
| `distance_matrix(coords)` | Calcule la matrice de distances euclidiennes entières (norme TSPLIB) |
| `tour_lengths(dist, tours)` | Calcule la longueur de chaque tour (vectorisé, `m` fourmis à la fois) |
| `nearest_neighbor_length(dist)` | Heuristique du plus proche voisin — sert à initialiser τ₀ |
| `OPTIMA` | Dictionnaire des optima connus : `berlin52=7542`, `eil76=538`, `kroA100=21282` |

---

### `aco.py` — Ant System (cœur ACO)
Implémentation de l'algorithme Ant System avec règle de transition interchangeable.

**Classes :**
- **`ProportionalRule`** — règle classique AS : `P(j) ∝ τᵅ · ηᵝ`
- **`ACO`** — moteur principal :
  - `__init__(dist, m, alpha, beta, rho, q, rule, seed)` : paramètres de l'algorithme
  - `_build_tours(tau)` : construit les `m` tours en parallèle (toutes les fourmis d'un coup)
  - `run(n_iter)` : exécute `n_iter` itérations et retourne un dictionnaire de résultats

**Sortie de `run()` :**
```python
{
  "best_len":   float,       # longueur du meilleur tour trouvé
  "best_tour":  np.array,    # séquence de villes du meilleur tour
  "history": {
    "best":        [float],  # meilleure longueur à chaque itération
    "iter_best":   [float],  # meilleure longueur de l'itération courante
    "congestion":  [float],  # congestion moyenne des arêtes
    "entropy":     [float],  # entropie des phéromones
    "diversity":   [int],    # nb d'arêtes uniques utilisées
  }
}
```

**Paramètres importants :**

| Paramètre | Défaut | Rôle |
|---|---|---|
| `m` | n (nb de villes) | Nombre de fourmis |
| `alpha` | 1.0 | Poids des phéromones |
| `beta` | 3.0 | Poids de l'heuristique (1/distance) |
| `rho` | 0.1 | Taux d'évaporation |
| `q` | 1.0 | Quantité de phéromone déposée |

---

### `game.py` — Jeu de Congestion
Variante AS avec théorie des jeux (réponse logit / quantal response).

**Modèle :**  
Chaque fourmi est un joueur. Le gain d'utiliser l'arête `(i,j)` est pénalisé si beaucoup de fourmis l'empruntent déjà dans la même itération :

```
u(i,j) = â(i,j) − λ · n(i,j) / m
P(j)   = softmax(u / T)
```

**Classe `CongestionRule(lam, temp)` :**
- `lam` : force de la pénalité de congestion (défaut `0.3`)
- `temp` : température logit / exploration (défaut `0.1`)

---

### `experiments.py` — Lancement des expériences
Lance les deux algorithmes (AS et AS-Congestion) sur les 3 benchmarks et produit les résultats.

**Usage :**
```powershell
# Benchmarks standards (berlin52, eil76, kroA100) — 20 runs × 200 itérations
python experiments.py

# Avec options personnalisées
python experiments.py --runs 30 --iters 300

# Instance de démo rapide (30 villes aléatoires)
python experiments.py --demo

# Fichiers spécifiques
python experiments.py berlin52.tsp --runs 10
```

**Sorties :**

| Fichier | Contenu |
|---|---|
| `results.csv` | Tableau récapitulatif : best, mean, std, gap, succès, temps |
| `histories.pkl` | Historiques complets de tous les runs (pour plot_results.py) |

**Affichage console :**
```
Instance : berlin52  (optimum=7542)
  AS      → best=7542.0  gap=1.80%  succ=65.0%  t=0.69s
  AS-Cong → best=7679.0  gap=6.35%  succ=5.0%   t=1.15s
  → Wilcoxon AS vs AS-Cong : p = 0.0001 (significatif α=0.05)
```

---

### `plot_results.py` — Génération des courbes
Lit `histories.pkl` et produit 5 graphiques dans le dossier `plots/`.

**Usage :**
```powershell
# Nécessite d'avoir lancé experiments.py avant
python plot_results.py
```

**Courbes générées :**

| Fichier | Description |
|---|---|
| `plots/convergence.png` | Meilleure longueur au fil des itérations (moyenne ± σ sur les runs) |
| `plots/gap_boxplot.png` | Boxplot des gaps à l'optimum par instance et algorithme |
| `plots/congestion_entropy.png` | Congestion des arêtes + entropie des phéromones au fil du temps |
| `plots/diversity.png` | Diversité des solutions explorées (arêtes uniques par itération) |
| `plots/scalability.png` | Gap moyen en fonction de la taille de l'instance (scalabilité) |

---

### `visualizer.py` — Animation Pygame 🐜
Interface graphique interactive montrant les fourmis se déplacer en temps réel.

**Usage :**
```powershell
# Menu de sélection (instance + algo + nb fourmis)
python visualizer.py

# Directement sur un fichier
python visualizer.py berlin52.tsp

# Instance de démo (30 villes)
python visualizer.py --demo
```

**Interface :**
- Carte à gauche : villes, phéromones (épaisseur des arêtes), meilleur tour (rouge), fourmis animées
- Panneau à droite : statistiques en direct, mini-graphe de convergence, boutons de contrôle

**Contrôles :**

| Touche / Clic | Action |
|---|---|
| `ESPACE` | Pause / Reprendre |
| `→` | Accélérer |
| `←` | Ralentir |
| `ESC` | Quitter |
| Bouton **↺ Recommencer** | Repart de zéro |

---

## 🚀 Ordre d'exécution recommandé

```powershell
# 1. Lancer les expériences (~ 5-10 min)
python experiments.py --runs 20 --iters 200

# 2. Générer les courbes
python plot_results.py

# 3. Ouvrir l'animation interactive
python visualizer.py
```

---

## 📦 Dépendances

| Package | Usage | Installation |
|---|---|---|
| `numpy` | Calcul vectorisé | `pacman -S mingw-w64-ucrt-x86_64-python-numpy` |
| `matplotlib` | Génération des courbes | `pacman -S mingw-w64-ucrt-x86_64-python-matplotlib` |
| `pygame` | Animation interactive | `pacman -S mingw-w64-ucrt-x86_64-python-pygame` |
| `scipy` | Test de Wilcoxon (optionnel) | `pacman -S mingw-w64-ucrt-x86_64-python-scipy` |

> ⚠️ Ce projet utilise **Python 3.14 (MSYS2/UCRT64)**. Les packages s'installent via `pacman`, pas `pip`.

---

## 📊 Résultats obtenus (20 runs × 200 itérations)

| Instance | Algo | Meilleur | Gap moyen | Succès ≤2% | Temps/run |
|---|---|---|---|---|---|
| berlin52 | **AS** | **7542** | **+1.80%** | **65%** | 0.69s |
| berlin52 | AS-Cong | 7679 | +6.35% | 5% | 1.15s |
| eil76 | **AS** | **548** | **+4.41%** | **5%** | 1.35s |
| eil76 | AS-Cong | 562 | +6.41% | 0% | 2.41s |
| kroA100 | **AS** | **22094** | **+6.87%** | **0%** | 2.44s |
| kroA100 | AS-Cong | 23850 | +14.01% | 0% | 4.61s |

**Observation** : l'AS classique surpasse l'AS-Congestion sur les 3 benchmarks.  
La pénalité de congestion nuit à la qualité des solutions quand λ et T ne sont pas finement ajustés.

---

## 👥 Équipe

Projet IVM2 — 2026  
Partie **ACO (Algorithme de Colonie de Fourmis)**
