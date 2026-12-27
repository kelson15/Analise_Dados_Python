# Música em duas cidades: o dia da semana faz diferença?

Análise de 65 079 registos de músicas tocadas em Springfield e Shelbyville, feita em Python com pandas.

**Resposta:** sim. À quarta-feira, a atividade desce em Springfield e sobe em Shelbyville.

![Percentagem da atividade de cada cidade por dia](img/ritmo-semanal.svg)

*In English: a pandas project that cleans 65,079 music-streaming records and compares listening activity by city and weekday. Springfield is quietest on Wednesday, while Shelbyville peaks that day.*

## Resultados

| Músicas tocadas | Segunda | Quarta | Sexta | Total |
|---|---:|---:|---:|---:|
| Springfield | 15 740 | 11 056 | 15 945 | 42 741 |
| Shelbyville | 5 614 | 7 003 | 5 895 | 18 512 |

- **O ritmo é diferente.** Em Springfield, a quarta tem cerca de 30% menos músicas do que a segunda. Em Shelbyville, tem cerca de 25% mais.
- **O total engana.** Olhando só para a soma das duas cidades, a quarta parece um dia fraco em todo o lado. É o peso de Springfield que esconde o pico de Shelbyville.
- **Mais músicas não significa ouvir mais.** Springfield tem mais do dobro das reproduções, mas também mais utilizadores. Por utilizador, a média é quase igual (1,46 e 1,49).

## Como os dados foram limpos

| Problema | Solução |
|---|---|
| Nomes de colunas com espaços e maiúsculas | `snake_case` em todas |
| Valores ausentes em `artist` (7567), `track` (1343) e `genre` (1198) | Preenchidos com `unknown` |
| 3826 linhas repetidas | Removidas; ficaram 61 253 |
| `hip`, `hop`, `hip-hop` e `hiphop` | Juntos em `hiphop` |

**Os valores ausentes mudam a conclusão?** Não. Cerca de 12% das linhas têm algum valor ausente, com percentagens parecidas em todas as cidades e dias (11,0% a 12,7%). Repeti a análise sem essas linhas e o padrão manteve-se: a quarta-feira representa 25,9% da atividade de Springfield nos dois casos, e 37,8% ou 37,9% da de Shelbyville.

## Experimentar

Precisas de Python 3.11 ou mais recente.

```bash
cd sprint2_musica_cidades
pip install -r requirements.txt
python -m unittest discover -s tests -v
python grafico.py
```

Para abrir o [notebook](analise.ipynb) no computador, instala também o Jupyter: `pip install jupyterlab`.

Os dados reais pertencem ao curso e **não estão neste repositório**. Sem eles, o código usa `dados/exemplo.csv`, que tem dados inventados, e um dos testes é ignorado. Mais em [dados/README.md](dados/README.md).

## Ficheiros

| Ficheiro | Para que serve |
|---|---|
| [analise.ipynb](analise.ipynb) | A análise passo a passo, com os resultados reais |
| [musica.py](musica.py) | As funções de limpeza e de contagem |
| [grafico.py](grafico.py) | Desenha o gráfico |
| [tests/](tests/test_musica.py) | Os testes automáticos |
| [dados/](dados/README.md) | Os dados de exemplo e a descrição das colunas |

## Limites

- Só há dados de três dias da semana e de uma única fonte.
- Não foi feito um teste estatístico, por isso não generalizo para toda a população.
- Os dados mostram o que aconteceu, mas não explicam porquê.

## Contexto

Projeto do Sprint 2 do curso de Analista de Dados da TripleTen, aprovado em dezembro de 2026. Esta versão foi reorganizada depois da avaliação, com testes, gráfico e a análise do efeito dos valores ausentes.
