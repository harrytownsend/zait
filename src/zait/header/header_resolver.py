from .header import Header

class HeaderResolver:

    @staticmethod
    def resolve_list(headers: list[Header]) -> str:
        "\n\n".join(headers)

    @staticmethod
    def resolve_dict(headers: dict[str, Header]) -> str:
        return HeaderResolver.resolve_list(headers.values)