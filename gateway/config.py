from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    HOST: str = "127.0.0.1"
    PORT: int = 9000
    BUFFER_SIZE: int = 4096
    BACKLOG: int = 5


    