from dataclasses import dataclass


@dataclass
class Produto:
    codigo: str
    nome: str
    preco: float
    quantidade: int
