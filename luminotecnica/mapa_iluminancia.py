import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import griddata

def gerar_mapa_iluminancia(valores):
    pontos = np.array([
        [1,1], [2,1], [3,1], [4,1],
        [1,2], [2,2], [3,2], [4,2],
        [1,3], [2,3], [3,3], [4,3],
        [1,4], [2,4], [3,4], [4,4],
        [2,5], [3,5]
    ])

    valores = np.array(valores, dtype=float)

    if len(valores) != 18:
        raise ValueError("O mapa exige 18 medicoes.")

    xi = np.linspace(0.5, 4.5, 150)
    yi = np.linspace(0.5, 5.5, 150)
    X, Y = np.meshgrid(xi, yi)

    Z = griddata(pontos, valores, (X,Y), method="linear")
    Zn = griddata(pontos, valores, (X,Y), method="nearest")
    Z = np.where(np.isnan(Z), Zn, Z)

    fig, ax = plt.subplots(figsize=(9,7))
    mapa = ax.contourf(X,Y,Z,levels=30,cmap="turbo")
    fig.colorbar(mapa,ax=ax,label="Iluminancia (lux)")

    ax.scatter(pontos[:,0],pontos[:,1],
               c=valores,cmap="turbo",
               edgecolors="black",s=100)

    for i,v in enumerate(valores):
        ax.annotate(f"{v:.0f}",pontos[i],
                    xytext=(0,9),textcoords="offset points",
                    ha="center",fontsize=8)

    ax.set_title("BETR-LUX | Mapa de Distribuicao de Iluminancia")
    ax.set_xlabel("Posicao horizontal")
    ax.set_ylabel("Posicao vertical")
    ax.set_xlim(0.5,4.5)
    ax.set_ylim(0.5,5.5)
    ax.set_aspect("equal")
    ax.text(0.02,0.98,
            f"Media: {np.mean(valores):.2f} lux",
            transform=ax.transAxes,va="top",
            bbox=dict(facecolor="white",alpha=0.9))

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    print("Este modulo deve ser chamado pelo BETR-LUX.")
