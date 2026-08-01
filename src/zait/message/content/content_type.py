from enum import Enum

class ContentType(Enum):
    ImageBase64 = "image_base64",
    ImageUrl = "image_url"
    Text = "text"