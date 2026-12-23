"""
Análise do câmbio (PTAX) com dados oficiais do Banco Central do Brasil.

Coleta as cotações de compra e venda do dólar dos últimos 12 meses
na API pública Olinda/BCB, calcula indicadores e gera um gráfico.
"""

from datetime import date, timedelta

import matplotlib.pyplot as plt
import pandas as pd
import requests

API_URL = (
    "https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/"
    "CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)"
)


def coletar_ptax(dias: int = 365) -> pd.DataFrame:
    """Busca as cotações PTAX do período na API do Banco Central."""
    fim = date.today()
    inicio = fim - timedelta(days=dias)
    params = {
        "@dataInicial": f"'{inicio.strftime('%m-%d-%Y')}'",
        "@dataFinalCotacao": f"'{fim.strftime('%m-%d-%Y')}'",
        "$format": "json",
        "$select": "cotacaoCompra,cotacaoVenda,dataHoraCotacao",
    }
    resposta = requests.get(API_URL, params=params, timeout=30)
    resposta.raise_for_status()
    registros = resposta.json()["value"]

    df = pd.DataFrame(registros)
    df["data"] = pd.to_datetime(df["dataHoraCotacao"]).dt.date
    df = (
        df.groupby("data")[["cotacaoCompra", "cotacaoVenda"]]
        .last()
        .reset_index()
        .sort_values("data")
    )
    return df


def calcular_indicadores(df: pd.DataFrame) -> pd.DataFrame:
    """Adiciona variação diária, médias móveis e volatilidade."""
    df = df.copy()
    df["variacao_dia_pct"] = df["cotacaoVenda"].pct_change() * 100
    df["media_movel_7d"] = df["cotacaoVenda"].rolling(7).mean()
    df["media_movel_30d"] = df["cotacaoVenda"].rolling(30).mean()
    df["volatilidade_30d"] = df["variacao_dia_pct"].rolling(30).std()
    return df


def resumir(df: pd.DataFrame) -> None:
    """Imprime um resumo executivo do período."""
    primeira, ultima = df.iloc[0], df.iloc[-1]
    variacao_periodo = (ultima["cotacaoVenda"] / primeira["cotacaoVenda"] - 1) * 100
    maior_alta = df.loc[df["variacao_dia_pct"].idxmax()]
    maior_queda = df.loc[df["variacao_dia_pct"].idxmin()]

    print(f"Período: {primeira['data']} a {ultima['data']}")
    print(f"Dólar venda: R$ {primeira['cotacaoVenda']:.4f} -> R$ {ultima['cotacaoVenda']:.4f}")
    print(f"Variação no período: {variacao_periodo:+.2f}%")
    print(f"Maior alta diária: {maior_alta['variacao_dia_pct']:+.2f}% em {maior_alta['data']}")
    print(f"Maior queda diária: {maior_queda['variacao_dia_pct']:+.2f}% em {maior_queda['data']}")
    print(f"Máxima do período: R$ {df['cotacaoVenda'].max():.4f}")
    print(f"Mínima do período: R$ {df['cotacaoVenda'].min():.4f}")


def gerar_grafico(df: pd.DataFrame, arquivo: str = "cambio_ptax.png") -> None:
    """Gera gráfico da cotação de venda com médias móveis."""
    plt.figure(figsize=(12, 6))
    plt.plot(df["data"], df["cotacaoVenda"], label="PTAX venda", linewidth=1.2)
    plt.plot(df["data"], df["media_movel_7d"], label="Média móvel 7d", linewidth=1)
    plt.plot(df["data"], df["media_movel_30d"], label="Média móvel 30d", linewidth=1)
    plt.title("Dólar PTAX (venda) — últimos 12 meses")
    plt.ylabel("R$ / US$")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(arquivo, dpi=150)
    print(f"Gráfico salvo em {arquivo}")


if __name__ == "__main__":
    dados = calcular_indicadores(coletar_ptax())
    resumir(dados)
    dados.to_csv("cambio_ptax.csv", index=False)
    gerar_grafico(dados)
