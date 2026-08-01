from enum import Enum

class MessageType(Enum):
    User = "user",
    ToolResult = "tool_result",