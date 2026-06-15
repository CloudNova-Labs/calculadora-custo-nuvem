# Calculadora de Custo em Nuvem

Projeto de software desenvolvido para a **Avaliação Repositiva** da disciplina Computação em Nuvem.

Calcula estimativas de custo mensal para recursos de computação em nuvem (instâncias, armazenamento e tráfego de rede).

## Organização

**CloudNova Labs** (organização fictícia)

## Requisitos

- Python 3.10 ou superior

## Como executar

```bash
python main.py
```

## Estrutura do projeto

```
calculadora-custo-nuvem/
├── main.py              # Ponto de entrada da aplicação
├── src/
│   ├── calculator.py    # Lógica de cálculo de custos
│   └── models.py        # Modelos de dados (Recursos)
└── requirements.txt
```

## Histórico de desenvolvimento

| Versão | Descrição |
|--------|-----------|
| v1.0 | Cálculo básico de instância e armazenamento |
| v1.1 | Suporte a desconto por reserva (branch `feature/desconto-reserva`) |
| v1.2 | Relatório detalhado e auditoria de alterações |

## Autor

Francisco — Computação em Nuvem
