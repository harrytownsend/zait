from .content.content import Content
from .message_type import MessageType

from typing import List

class Message:

    type: MessageType
    content: List[Content]

    def __init__(
        self,
        type: MessageType,
        content: List[Content] | None = None
    ):
        self.type = type
        self.content = content if content else []