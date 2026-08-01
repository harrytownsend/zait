from .content import Content
from .content_type import ContentType

from dataclasses import dataclass

@dataclass
class ContentImageBase64(Content):

    mime_type: str
    data: str

    def __init__(self, mime_type: str, data: str):
        super().__init__(type=ContentType.ImageBase64)
        self.mime_type = mime_type
        self.data = data
