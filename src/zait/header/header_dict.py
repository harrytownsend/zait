from .header import Header
from .header_resolver import HeaderResolver

class HeaderDict(Header):
    
    headers: dict[str, Header]

    def __init__(self, headers: dict[str, Header] | None = None):
        self.headers = headers if headers else {}

    def resolve(self) -> str:
        return HeaderResolver.resolve_dict(self.headers)