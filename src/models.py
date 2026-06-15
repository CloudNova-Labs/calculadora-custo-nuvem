"""Modelos de dados para recursos de nuvem."""

from dataclasses import dataclass


@dataclass
class RecursoNuvem:
    """Representa um recurso provisionado em nuvem."""

    nome: str
    tipo: str  # instancia, armazenamento, rede
    quantidade: float
    preco_unitario: float  # USD por unidade/mês

    @property
    def custo_mensal(self) -> float:
        return self.quantidade * self.preco_unitario


@dataclass
class EstimativaCusto:
    """Resultado consolidado da estimativa de custo."""

    recursos: list[RecursoNuvem]
    desconto_percentual: float = 0.0

    @property
    def subtotal(self) -> float:
        return sum(r.custo_mensal for r in self.recursos)

    @property
    def desconto(self) -> float:
        return self.subtotal * (self.desconto_percentual / 100)

    @property
    def total(self) -> float:
        return self.subtotal - self.desconto
