"""Continuous benchmark functions (minimisation), vectorised over a swarm.

Every function takes X of shape (N, D) and returns a vector of N values.
"""
import numpy as np


def sphere(X):
    return np.sum(X ** 2, axis=1)


def rastrigin(X):
    return 10.0 * X.shape[1] + np.sum(X ** 2 - 10.0 * np.cos(2 * np.pi * X), axis=1)


def rosenbrock(X):
    return np.sum(100.0 * (X[:, 1:] - X[:, :-1] ** 2) ** 2 + (1.0 - X[:, :-1]) ** 2, axis=1)


def ackley(X):
    return (-20.0 * np.exp(-0.2 * np.sqrt(np.mean(X ** 2, axis=1)))
            - np.exp(np.mean(np.cos(2 * np.pi * X), axis=1)) + 20.0 + np.e)


def griewank(X):
    i = np.arange(1, X.shape[1] + 1)
    return 1.0 + np.sum(X ** 2, axis=1) / 4000.0 - np.prod(np.cos(X / np.sqrt(i)), axis=1)


# name: (function, lower bound, upper bound, success threshold on the error f - f*)
# Thresholds are deliberately explicit and adjustable: "success" = error <= threshold.
REGISTRY = {
    "sphere":     (sphere,     -100.0,  100.0,  1e-6),
    "rastrigin":  (rastrigin,    -5.12,   5.12, 1.0),
    "rosenbrock": (rosenbrock,  -30.0,   30.0,  1.0),
    "ackley":     (ackley,      -32.768, 32.768, 1e-3),
    "griewank":   (griewank,   -600.0,  600.0,  1e-2),
}


class ContinuousProblem:
    family = "continuous"

    def __init__(self, name, dim):
        if name not in REGISTRY:
            raise ValueError(f"Unknown function '{name}'. Available: {list(REGISTRY)}")
        self.name = name
        self.dim = int(dim)
        self.func, self.lower, self.upper, self.threshold = REGISTRY[name]
        self.optimum = 0.0
        self.instance = f"{name}_D{self.dim}"

    @property
    def target(self):
        """Objective value under which a run counts as a success."""
        return self.optimum + self.threshold

    def evaluate(self, X):
        return self.func(X)

    def error(self, values):
        return np.asarray(values) - self.optimum


def make_problem(name, dim):
    return ContinuousProblem(name, dim)
