from abc import ABC, abstractmethod


class BaseSolver(ABC):

    @abstractmethod
    def solve(self, parsed):
        pass