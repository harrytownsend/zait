from abc import ABC, abstractmethod

from ..message.message import Message
from ..response.response_async import ResponseAsync
from ..response.response_sync import ResponseSync

class Model(ABC):

    @abstractmethod
    def send_async(
        message: Message,
    ) -> ResponseAsync:
        pass

    @abstractmethod
    def send_sync(
        message: Message,
    ) -> ResponseSync:
        pass