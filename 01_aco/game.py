"""Composant « théorie des jeux » : jeu de congestion (réponse logit).

Joueurs     : les m fourmis
Ressources  : les arêtes (i,j)
Stratégies  : choisir la ville suivante j parmi les non visitées
Gain        : u_k(i,j) = ln(tau_ij^a * eta_ij^b) - lam * n_ij / m
              n_ij = nb de fourmis ayant déjà emprunté (i,j) à cette itération
              (n_ij/m in [0,1] : lam est comparable d'un problème à l'autre)
Décision    : P(j) = softmax(u / T)   (quantal response / logit)

Propriété clé : avec lam = 0 et T = 1, exp(u) = tau^a * eta^b, donc la règle
est EXACTEMENT celle de l'Ant System. Le jeu n'agit donc que via la
congestion (lam) et la température (T).
"""
import numpy as np
from aco import sample_next


class CongestionRule:
    def __init__(self, lam=1.0, temp=1.0):
        self.lam, self.temp = lam, temp
        self.name = f"AS-Congestion(lam={lam},T={temp})"

    def choose(self, attr, cur, visited, load, m, rng):
        with np.errstate(divide="ignore"):
            u = np.log(attr[cur]) - self.lam * load[cur] / m
        z = u / self.temp
        z[visited] = -np.inf
        z -= z.max(axis=1, keepdims=True)
        p = np.exp(z)
        p /= p.sum(axis=1, keepdims=True)
        return sample_next(p, visited, rng)