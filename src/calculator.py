"""Lógica de cálculo de custos em nuvem."""

from src.models import RecursoNuvem


def calcular_custo_total(recursos: list[RecursoNuvem]) -> float:
    """Calcula o custo mensal total para uma lista de recursos."""
    return sum(r.custo_mensal for r in recursos)


def formatar_relatorio(recursos: list[RecursoNuvem], total: float) -> str:
    """Gera relatório textual da estimativa de custo."""
    linhas = ["=== Relatório de Custo em Nuvem ===", ""]

    for recurso in recursos:
        linhas.append(
            f"  {recurso.nome} ({recurso.tipo}): "
            f"{recurso.quantidade} x ${recurso.preco_unitario:.2f} = "
            f"${recurso.custo_mensal:.2f}/mês"
        )

    linhas.append("")
    linhas.append(f"  TOTAL: ${total:.2f}/mês")
    return "\n".join(linhas)
