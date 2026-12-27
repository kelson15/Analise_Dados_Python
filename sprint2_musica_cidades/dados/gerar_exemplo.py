"""Cria dados/exemplo.csv: dados INVENTADOS com os mesmos defeitos do original."""
import csv
import random
from pathlib import Path

random.seed(2)
GENEROS = ["pop", "rock", "dance", "hiphop", "hip", "hop", "hip-hop", None]
PESOS = {
    "Springfield": {"Monday": 150, "Wednesday": 105, "Friday": 155},
    "Shelbyville": {"Monday": 55, "Wednesday": 70, "Friday": 60},
}

linhas = []
for cidade, dias in PESOS.items():
    for dia, total in dias.items():
        for _ in range(total):
            n = len(linhas) + 1
            linhas.append([
                f"U{random.randint(1, 350):04d}",
                f"Musica {n}" if random.random() > 0.05 else None,
                f"Artista {random.randint(1, 60)}" if random.random() > 0.12 else None,
                random.choice(GENEROS),
                cidade,
                f"{random.randint(8, 21):02d}:{random.randint(0, 59):02d}:{random.randint(0, 59):02d}",
                dia,
            ])
linhas += random.sample(linhas, 30)  # 30 linhas repetidas
random.shuffle(linhas)

with open(Path(__file__).with_name("exemplo.csv"), "w", newline="", encoding="utf-8") as f:
    escritor = csv.writer(f, lineterminator="\n")
    escritor.writerow(["  userID", "Track", "artist", "genre", "  City  ", "time", "Day"])
    escritor.writerows(linhas)
