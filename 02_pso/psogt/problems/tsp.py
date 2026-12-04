"""TSP: TSPLIB parser and a tour-length evaluator (vectorised over a swarm of tours)."""
import os
import numpy as np

# Best known / optimal tour lengths of common TSPLIB symmetric instances.
KNOWN_OPTIMA = {
    "eil51": 426, "berlin52": 7542, "st70": 675, "eil76": 538, "pr76": 108159,
    "kroA100": 21282, "kroB100": 22141, "kroC100": 20749, "eil101": 629,
    "lin105": 14379, "ch130": 6110, "ch150": 6528, "kroA150": 26524,
    "kroA200": 29368, "a280": 2579,
}


def parse_tsplib(path):
    """Read a TSPLIB file with NODE_COORD_SECTION. Returns (name, coords, weight_type)."""
    name = os.path.splitext(os.path.basename(path))[0]
    weight_type = "EUC_2D"
    coords = []
    in_coords = False
    with open(path, "r") as fh:
        for raw in fh:
            line = raw.strip()
            if not line:
                continue
            if line.startswith("NODE_COORD_SECTION"):
                in_coords = True
                continue
            if line.startswith("EOF"):
                break
            if in_coords:
                parts = line.split()
                coords.append((float(parts[1]), float(parts[2])))
            elif ":" in line:
                key, val = [s.strip() for s in line.split(":", 1)]
                if key == "NAME":
                    name = val
                elif key == "EDGE_WEIGHT_TYPE":
                    weight_type = val
    if not coords:
        raise ValueError(f"No NODE_COORD_SECTION found in {path}")
    return name, np.array(coords, dtype=float), weight_type


def distance_matrix(coords, weight_type="EUC_2D"):
    diff = coords[:, None, :] - coords[None, :, :]
    d = np.sqrt((diff ** 2).sum(axis=2))
    if weight_type == "EUC_2D":            # TSPLIB nint rounding
        return np.floor(d + 0.5)
    if weight_type == "CEIL_2D":
        return np.ceil(d)
    if weight_type == "ATT":
        r = np.sqrt(((diff ** 2).sum(axis=2)) / 10.0)
        t = np.floor(r + 0.5)
        return np.where(t < r, t + 1, t)
    raise ValueError(f"Unsupported EDGE_WEIGHT_TYPE: {weight_type}")


class TSPProblem:
    family = "tsp"

    def __init__(self, path, tol=0.10):
        self.path = path
        self.name, self.coords, wt = parse_tsplib(path)
        self.n = len(self.coords)
        self.dist = distance_matrix(self.coords, wt)
        self.optimum = KNOWN_OPTIMA.get(self.name)   # may be None for unknown instances
        self.tol = tol                                # success = within tol of the optimum
        self.instance = self.name

    @property
    def target(self):
        return None if self.optimum is None else self.optimum * (1.0 + self.tol)

    def lengths(self, P):
        """Tour lengths of a batch of permutations P (N, n)."""
        return self.dist[P, np.roll(P, -1, axis=1)].sum(axis=1)

    evaluate = lengths

    def error(self, values):
        """Relative gap to the optimum, in percent."""
        if self.optimum is None:
            return np.asarray(values, dtype=float)
        return 100.0 * (np.asarray(values) - self.optimum) / self.optimum
