import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import matplotlib.patheffects as path_effects

from app import analisar_bosses, carregar_dados


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "grafico_focos_combate.png")


def main():
    bosses, equipamentos = carregar_dados()
    analise = analisar_bosses(bosses, equipamentos)
    dados = pd.DataFrame(
        [
            {
                "Boss": linha["nome"],
                "Capítulo": linha["capitulo"],
                **linha["pontuacoes"],
            }
            for linha in analise
        ]
    )

    categorias = ["Defensivo", "Magia", "Ataque"]
    y = np.arange(len(dados))
    altura_barra = 0.24
    cores = ["#00E5FF", "#FF4FD8", "#FFD166"]

    fig, ax = plt.subplots(figsize=(10, 6), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    for indice, (categoria, cor) in enumerate(zip(categorias, cores)):
        posicoes = y + (indice - 1) * altura_barra
        barras = ax.barh(
            posicoes,
            dados[categoria],
            height=altura_barra,
            color=cor,
            edgecolor="#000000",
            label=categoria,
        )
        ax.bar_label(barras, padding=3, color="#000000", fontsize=7)

    ax.set_yticks(y, dados["Boss"], color="#000000", fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("PONTOS DE ATRIBUTO", color="#000000", fontsize=8)
    titulo = ax.set_title(
        "COMPARAÇÃO DE FOCOS DE COMBATE POR BOSS",
        color="#FFFFFF",
        pad=12,
        fontsize=11,
    )
    titulo.set_path_effects(
        [path_effects.Stroke(linewidth=2, foreground="#000000"), path_effects.Normal()]
    )
    ax.tick_params(axis="x", colors="#000000", labelsize=7)
    ax.tick_params(axis="y", colors="#000000", labelsize=7)
    for spine in ax.spines.values():
        spine.set_color("#000000")
    ax.grid(axis="x", color="#000000", alpha=0.25, linestyle="--")
    ax.legend(
        facecolor="#FFFFFF",
        edgecolor="#000000",
        labelcolor="#000000",
    )

    fig.text(
        0.5,
        0.01,
        "PONTUAÇÃO AGREGADA DOS MELHORES EQUIPAMENTOS DISPONÍVEIS PARA KRIS, SUSIE E RALSEI",
        ha="center",
        color="#000000",
        fontsize=6,
    )
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    fig.savefig(OUTPUT_FILE, dpi=120, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Gráfico salvo em: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
