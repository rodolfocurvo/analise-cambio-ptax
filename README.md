# Análise do Câmbio (PTAX) com Python

Projeto de portfólio de análise de dados: coleta a cotação oficial do dólar (PTAX) na API pública do Banco Central do Brasil, trata os dados com pandas e gera indicadores e gráficos da variação cambial.

## Por que este projeto
Venho de operações comerciais e financeiras B2B (câmbio e comércio exterior) e estou em transição para análise de dados e cibersegurança. Este projeto une o domínio que já conheço — câmbio — com a técnica que estou construindo: Python, APIs e análise de dados.

## O que ele faz
- Coleta cotações PTAX (compra e venda) dos últimos 12 meses via API Olinda/BCB
- Limpa e organiza os dados em um DataFrame (pandas)
- Calcula variação diária e mensal, médias móveis de 7 e 30 dias e volatilidade
- Identifica maiores altas e quedas do período
- Gera gráfico da série histórica com médias móveis (matplotlib)
- Exporta os dados tratados em CSV

## Resultado
![Dólar PTAX — últimos 12 meses](cambio_ptax.svg)

## Como rodar
```bash
pip install -r requirements.txt
python analise_cambio.py
```

## Tecnologias
Python · pandas · requests · matplotlib · API do Banco Central (Olinda)

## Autor
Rodolfo Curvo — transição para Analista de Dados / Cibersegurança Júnior
