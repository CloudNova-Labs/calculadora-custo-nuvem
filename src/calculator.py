"""Lógica de cálculo de custos em nuvem."""

from src.models import EstimativaCusto, RecursoNuvem


def calcular_custo(recursos: list[RecursoNuvem], desconto: float = 0.0) -> EstimativaCusto:
    """Calcula a estimativa de custo mensal para uma lista de recursos."""
    return EstimativaCusto(recursos=recursos, desconto_percentual=desconto)


def formatar_relatorio(estimativa: EstimativaCusto) -> str:
    """Gera relatório textual da estimativa de custo."""
    linhas = ["=== Relatório de Custo em Nuvem ===", ""]

    for recurso in estimativa.recursos:
        linhas.append(
            f"  {recurso.nome} ({recurso.tipo}): "
            f"{recurso.quantidade} x ${recurso.preco_unitario:.2f} = "
            f"${recurso.custo_mensal:.2f}/mês"
        )

    linhas.append("")
    linhas.append(f"  Subtotal:  ${estimativa.subtotal:.2f}/mês")

    if estimativa.desconto_percentual > 0:
        linhas.append(
            f"  Desconto ({estimativa.desconto_percentual:.0f}%): "
            f"-${estimativa.desconto:.2f}/mês"
        )

    linhas.append(f"  TOTAL:     ${estimativa.total:.2f}/mês")
    return "\n".join(linhas)
