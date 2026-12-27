"""Limpeza e análise das músicas tocadas em Springfield e Shelbyville."""
from pathlib import Path

import pandas as pd

PASTA = Path(__file__).resolve().parent
DADOS_REAIS = PASTA / "dados" / "music_project_en.csv"
DADOS_EXEMPLO = PASTA / "dados" / "exemplo.csv"

DIAS = ["Monday", "Wednesday", "Friday"]
COLUNAS_COM_AUSENTES = ["track", "artist", "genre"]
GENEROS_ERRADOS = ["hip", "hop", "hip-hop"]


def escolher_dados():
    """Usa os dados reais, se existirem. Senão, usa o exemplo inventado."""
    return DADOS_REAIS if DADOS_REAIS.exists() else DADOS_EXEMPLO


def corrigir_cabecalhos(df):
    """Põe os nomes das colunas em snake_case."""
    df = df.copy()
    df.columns = [coluna.lower().strip() for coluna in df.columns]
    return df.rename(columns={"userid": "user_id"})


def preencher_ausentes(df):
    """Troca os valores ausentes de track, artist e genre por 'unknown'."""
    return df.fillna({coluna: "unknown" for coluna in COLUNAS_COM_AUSENTES})


def remover_duplicados(df):
    """Remove as linhas iguais e junta os nomes diferentes de hiphop."""
    df = df.drop_duplicates().reset_index(drop=True)
    df["genre"] = df["genre"].replace(GENEROS_ERRADOS, "hiphop")
    return df


def limpar(df):
    """Faz a limpeza completa, pela ordem usada na análise."""
    return remover_duplicados(preencher_ausentes(corrigir_cabecalhos(df)))


def number_tracks(df, day, city):
    """Conta as músicas tocadas num dia e numa cidade."""
    filtrado = df[df["day"] == day]
    filtrado = filtrado[filtrado["city"] == city]
    return int(filtrado["user_id"].count())


def tabela_cidade_dia(df):
    """Músicas tocadas por cidade (linhas) e por dia (colunas)."""
    cidades = sorted(df["city"].unique(), reverse=True)
    return pd.DataFrame(
        {dia: [number_tracks(df, dia, cidade) for cidade in cidades] for dia in DIAS},
        index=pd.Index(cidades, name="city"),
    )


def ritmo_semanal(df):
    """Percentagem da atividade de cada cidade que acontece em cada dia."""
    tabela = tabela_cidade_dia(df)
    return (tabela.div(tabela.sum(axis=1), axis=0) * 100).round(1)


def sem_ausentes(df):
    """Fica só com as linhas em que track, artist e genre são conhecidos."""
    return df[~df[COLUNAS_COM_AUSENTES].eq("unknown").any(axis=1)]
