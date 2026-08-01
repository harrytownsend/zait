from .content import Content
from .content_type import ContentType

from dataclasses import dataclass

@dataclass
class ContentImageUrl(Content):

    url: str

    def __init__(self, url: str):
        super().__init__(type=ContentType.ImageUrl)
        self.url = url