from abc import ABC, abstractmethod

from ..message.message import Message
from ..response import Response

class Model(ABC):

    @abstractmethod
    def send(
        self,
        message: Message,
        append_request_to_conversation: bool = True,
        append_response_to_conversation: bool = True,
    ) -> Response:
        pass