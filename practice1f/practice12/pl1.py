from abc import ABC, abstractmethod


class DataManager(ABC):
    @abstractmethod
    def save(self, data):
        pass

    @abstractmethod
    def load(self):
        pass
