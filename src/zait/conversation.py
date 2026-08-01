from .header.header import Header
from .message.message import Message
from .tool import Tool

from typing import List, Dict

class Conversation:
    
    system_messages: List[Message]
    headers: Dict[str, Header]
    headers_cache: Dict[str, str]
    tools: Dict[str, Tool]
    messages: List[Message]

    def clear_headers_cache(self) -> None:
        self.headers_cache.clear()
    
    def clear_messages(
        self,
        clear_headers: bool = True,    
    ) -> None:
        self.messages.clear()

        if clear_headers:
            self.clear_headers_cache()