"""Lecture des instances TSPLIB (EUC_2D) et utilitaires TSP."""
import math
import numpy as np


def read_tsplib(path):
    """Retourne (nom, coords) pour un fichier .tsp de type EUC_2D."""
    name, coords, in_coords, ewt = path, [], False, "EUC_2D"
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line == "EOF":
                continue
            if line.startswith("NAME"):
                name = line.split(":")[1].strip()
            elif line.startswith("EDGE_WEIGHT_TYPE"):
                ewt = line.split(":")[1].strip()
            elif line.startswith("NODE_COORD_SECTION"):
                in_coords = True
            elif in_coords:
                p = line.split()
                coords.append((float(p[1]), float(p[2])))
    if ewt != "EUC_2D":
        raise ValueError(f"Type {ewt} non géré (EUC_2D seulement)")
    return name, np.array(coords)


def distance_matrix(coords):
    """Distances euclidiennes arrondies à l'entier le plus proche (nint),
    comme dans TSPLIB, pour retrouver les optima officiels."""
    diff = coords[:, None, :] - coords[None, :, :]
    d = np.sqrt((diff ** 2).sum(-1))
    return np.floor(d + 0.5)


def tour_lengths(dist, tours):
    """Longueur de chaque tour (tours : tableau m x n de villes)."""
    return dist[tours, np.roll(tours, -1, axis=1)].sum(axis=1)


def nearest_neighbor_length(dist):
    n = len(dist)
    visited = np.zeros(n, bool)
    cur, total = 0, 0.0
    visited[0] = True
    for _ in range(n - 1):
        d = np.where(visited, np.inf, dist[cur])
        nxt = int(d.argmin())
        total += dist[cur, nxt]
        visited[nxt] = True
        cur = nxt
    return total + dist[cur, 0]


# Optima connus (TSPLIB)
OPTIMA = {"berlin52": 7542, "eil76": 538, "kroA100": 21282}