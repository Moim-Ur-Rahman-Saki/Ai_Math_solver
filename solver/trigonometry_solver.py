from solver.base_solver import BaseSolver
from solver.sympy_solver import SympySolver


class TrigonometrySolver(BaseSolver):

    def __init__(self):
        self.sympy = SympySolver()

    def solve(self, parsed):
        return self.sympy.solve(parsed)