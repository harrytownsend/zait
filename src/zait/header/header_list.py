from .header import Header
from .header_resolver import HeaderResolver

class HeaderList(Header):
    
    headers: list[Header]

    def __init__(self, headers: list[Header] | None = None):
        self.headers = headers if headers else []

    def resolve(self) -> str:
        return HeaderResolver.resolve_list(self.headers)