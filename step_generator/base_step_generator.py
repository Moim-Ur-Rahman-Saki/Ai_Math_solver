from abc import ABC, abstractmethod


class BaseStepGenerator(ABC):

    @abstractmethod
    def generate(self, parsed, solution):
        pass