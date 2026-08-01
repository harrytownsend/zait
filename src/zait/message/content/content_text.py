from .content import Content
from .content_type import ContentType

from dataclasses import dataclass

@dataclass
class ContentText(Content):

    text: str

    def __init__(self, text: str):
        super().__init__(type=ContentType.Text)
        self.text = text