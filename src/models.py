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
