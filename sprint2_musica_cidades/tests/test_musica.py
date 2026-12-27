"""Testes. Uso, na pasta do projeto: python -m unittest discover -s tests -v"""
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import grafico
import musica


def tabela_pequena():
    colunas = ["  userID", "Track", "artist", "genre", "  City  ", "time", "Day"]
    linhas = [
        ["A", "t1", "a1", "hip", "Springfield", "10:00:00", "Monday"],
        ["A", "t1", "a1", "hip", "Springfield", "10:00:00", "Monday"],  # repetida
        ["B", None, "a2", "hop", "Springfield", "11:00:00", "Friday"],
        ["C", "t3", None, "hip-hop", "Shelbyville", "12:00:00", "Wednesday"],
        ["D", "t4", "a4", None, "Shelbyville", "13:00:00", "Wednesday"],
        ["E", "t5", "a5", "triphop", "Shelbyville", "14:00:00", "Monday"],
    ]
    return pd.DataFrame(linhas, columns=colunas)


class TesteLimpeza(unittest.TestCase):
    def setUp(self):
        self.original = tabela_pequena()
        self.df = musica.limpar(self.original)

    def test_cabecalhos(self):
        self.assertEqual(
            list(self.df.columns),
            ["user_id", "track", "artist", "genre", "city", "time", "day"],
        )

    def test_sem_ausentes_nem_duplicados(self):
        self.assertEqual(int(self.df.isna().sum().sum()), 0)
        self.assertEqual(int(self.df.duplicated().sum()), 0)
        self.assertEqual(len(self.df), 5)

    def test_generos(self):
        # triphop é outro género: não pode ser trocado
        self.assertEqual(set(self.df["genre"]), {"hiphop", "unknown", "triphop"})

    def test_nao_altera_a_tabela_original(self):
        pd.testing.assert_frame_equal(self.original, tabela_pequena())


class TesteContagens(unittest.TestCase):
    def setUp(self):
        self.df = musica.limpar(tabela_pequena())

    def test_number_tracks(self):
        self.assertEqual(musica.number_tracks(self.df, "Wednesday", "Shelbyville"), 2)
        self.assertEqual(musica.number_tracks(self.df, "Wednesday", "Springfield"), 0)

    def test_tabela_soma_todas_as_linhas(self):
        self.assertEqual(int(musica.tabela_cidade_dia(self.df).to_numpy().sum()), len(self.df))

    def test_sem_ausentes(self):
        self.assertEqual(set(musica.sem_ausentes(self.df)["user_id"]), {"A", "E"})


class TesteExemplo(unittest.TestCase):
    def test_exemplo_completo(self):
        bruto = pd.read_csv(musica.DADOS_EXEMPLO)
        df = musica.limpar(bruto)
        self.assertEqual(len(bruto) - len(df), 30)
        ET.fromstring(grafico.desenhar(musica.ritmo_semanal(df)))


@unittest.skipUnless(musica.DADOS_REAIS.exists(), "dados do curso não incluídos")
class TesteDadosReais(unittest.TestCase):
    def test_resultados_do_projeto(self):
        df = musica.limpar(pd.read_csv(musica.DADOS_REAIS))
        self.assertEqual(len(df), 61253)
        tabela = musica.tabela_cidade_dia(df)
        self.assertEqual(tabela.loc["Springfield"].tolist(), [15740, 11056, 15945])
        self.assertEqual(tabela.loc["Shelbyville"].tolist(), [5614, 7003, 5895])
        self.assertEqual(len(musica.sem_ausentes(df)), 53847)


if __name__ == "__main__":
    unittest.main()
