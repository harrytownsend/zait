from .header import Header

from typing import Callable

class HeaderFunction(Header):
    
    _function: Callable[[], str]

    def __init__(self, function: Callable[[], str]):
        self._function = function

    def resolve(self) -> str:
        return self._function()