"""Calculadora de Custo em Nuvem — CloudNova Labs."""

from src.calculator import calcular_custo_total, formatar_relatorio
from src.models import RecursoNuvem


def main() -> None:
    recursos = [
        RecursoNuvem("EC2 t3.medium", "instancia", 2, 30.37),
        RecursoNuvem("S3 Standard", "armazenamento", 500, 0.023),
        RecursoNuvem("Transferência de dados", "rede", 100, 0.09),
    ]

    total = calcular_custo_total(recursos)
    print(formatar_relatorio(recursos, total))


if __name__ == "__main__":
    main()
