from .content_type import ContentType

class Content:
    
    type: ContentType

    def __init__(self, type:ContentType):
        if not isinstance(type, ContentType):
            raise Exception("Content must have a content type.")

        self.type = type