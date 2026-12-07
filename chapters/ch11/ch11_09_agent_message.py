"""Section 11.9. Validate a typed message at the boundary between workers."""
from dataclasses import asdict, dataclass
import json


@dataclass(frozen=True)
class AgentMessage:
    sender: str
    recipient: str
    run_id: str
    content: str
    version: int = 1

    def __post_init__(self):
        if type(self.version) is not int or self.version != 1:
            raise ValueError("Unsupported message version")
        for value in (self.sender, self.recipient, self.run_id, self.content):
            if not isinstance(value, str) or not value.strip():
                raise ValueError("Message fields must be nonempty strings")

    def encode(self):
        return json.dumps(asdict(self))

    @classmethod
    def decode(cls, raw):
        fields = json.loads(raw)
        if not isinstance(fields, dict) or "version" not in fields:
            raise ValueError("Missing versioned envelope")
        return cls(**fields)


if __name__ == "__main__":
    message = AgentMessage("extractor", "writer", "case-7", "Receipt signed")
    print(AgentMessage.decode(message.encode()))
