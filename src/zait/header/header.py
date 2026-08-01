from abc import ABC, abstractmethod

class Header(ABC):
    
    @abstractmethod
    def resolve(self) -> str:
        pass