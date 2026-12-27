"""Desenha img/ritmo-semanal.svg a partir dos dados. Uso: python grafico.py"""
import pandas as pd

import musica

CORES = {"Springfield": "#257de0", "Shelbyville": "#f47230"}
NOMES = {"Monday": "Segunda", "Wednesday": "Quarta", "Friday": "Sexta"}


def desenhar(ritmo, nota=""):
    base, escala, largura = 300, 5, 24
    p = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 380" role="img" '
        'aria-label="Percentagem da atividade semanal de cada cidade por dia" '
        'font-family="system-ui, sans-serif" font-size="13" fill="#666666">',
        '<rect width="640" height="380" fill="#ffffff"/>',
        '<text x="24" y="32" font-size="18" font-weight="600" fill="#191919">'
        "Atividade por dia em cada cidade</text>",
        '<text x="24" y="54">% das músicas de cada cidade, nos três dias analisados</text>',
    ]
    for i, (cidade, cor) in enumerate(CORES.items()):
        x = 24 + i * 120
        p.append(f'<rect x="{x}" y="70" width="12" height="12" rx="2" fill="{cor}"/>')
        p.append(f'<text x="{x + 18}" y="81" fill="#191919">{cidade}</text>')
    for valor in (0, 10, 20, 30, 40):
        y = base - valor * escala
        p.append(f'<line x1="60" x2="616" y1="{y}" y2="{y}" stroke="#e5e5e5"/>')
        p.append(f'<text x="52" y="{y + 4}" text-anchor="end">{valor}%</text>')
    for i, dia in enumerate(musica.DIAS):
        centro = 152 + i * 186
        for j, (cidade, cor) in enumerate(CORES.items()):
            valor = float(ritmo.loc[cidade, dia])
            x = centro - 26 + j * 28
            topo = base - valor * escala
            p.append(
                f'<path d="M{x} {base}V{topo + 4:.1f}Q{x} {topo:.1f} {x + 4} {topo:.1f}'
                f"H{x + largura - 4}Q{x + largura} {topo:.1f} {x + largura} {topo + 4:.1f}"
                f'V{base}Z" fill="{cor}"><title>{cidade}, {NOMES[dia]}: {valor}%</title></path>'
            )
            if dia == "Wednesday":
                # a história está na quarta-feira: só aí mostra o número
                lado, ancora = (x - 2, "end") if j == 0 else (x + largura + 6, "start")
                p.append(
                    f'<text x="{lado}" y="{topo + 12:.1f}" text-anchor="{ancora}" '
                    f'fill="#191919" font-weight="600">{str(valor).replace(".", ",")}%</text>'
                )
        p.append(f'<text x="{centro}" y="{base + 22}" text-anchor="middle" fill="#191919">{NOMES[dia]}</text>')
    p.append(f'<text x="24" y="358" font-size="12">{nota}</text></svg>')
    return "\n".join(p) + "\n"


if __name__ == "__main__":
    origem = musica.escolher_dados()
    df = musica.limpar(pd.read_csv(origem))
    if origem == musica.DADOS_REAIS:
        destino, nota = "ritmo-semanal.svg", "Fonte: dados do curso TripleTen, 61 253 registos depois da limpeza."
        nota = nota.replace("61 253", f"{len(df):,}".replace(",", " "))
    else:
        destino, nota = "ritmo-semanal-exemplo.svg", "Dados inventados (dados/exemplo.csv). Não são os resultados do projeto."
    caminho = musica.PASTA / "img" / destino
    caminho.write_text(desenhar(musica.ritmo_semanal(df), nota), encoding="utf-8")
    print("Gráfico gravado em", caminho.relative_to(musica.PASTA).as_posix())
