from abc import ABC, abstractmethod

class Item(ABC):

    @abstractmethod
    def get_nome(self):
        pass

    @abstractmethod
    def usar(self, jogador):
        pass