"""Pure strategies of the evolutionary game.

A strategy is a *behaviour* a particle can adopt for one iteration: a triple of
PSO coefficients (w, c1, c2) plus the kind of social exemplar it imitates.
"""
from dataclasses import dataclass

# Social-exemplar kinds
GBEST = 0    # attracted by the best personal-best of the whole swarm
LBEST = 1    # attracted by the best personal-best in a ring neighbourhood
RANDOM = 2   # attracted by the personal-best of a random particle


@dataclass(frozen=True)
class Strategy:
    name: str
    w: float
    c1: float
    c2: float
    kind: int


# The reference configuration of Clerc & Kennedy (constriction PSO)
W_STD, C_STD = 0.7298, 1.49618


def default_strategies():
    """Three strategies spanning the exploration <-> exploitation axis."""
    return [
        Strategy("EXPLORE", w=0.90,  c1=2.0, c2=1.0, kind=RANDOM),
        Strategy("BALANCED", w=W_STD, c1=C_STD, c2=C_STD, kind=LBEST),
        Strategy("EXPLOIT", w=0.40,  c1=1.0, c2=2.0, kind=GBEST),
    ]
