from dataclasses import dataclass

@dataclass(frozen=True)
class Order:
    SIDE: str
    SYMBOL: str
    QUANTITY: int
    PRICE: float