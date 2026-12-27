import matplotlib
matplotlib.use("Agg")  # Fonctionne aussi sans interface graphique.
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from scipy.stats import binom


def tracer(df, tableau, loi, p, dossier):
    bleu, orange = "#116477", "#c34c22"

    def enregistrer(nom, titre, x, y):
        ax.set(title=titre, xlabel=x, ylabel=y)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False)
        fig.tight_layout()
        fig.savefig(dossier / nom, dpi=160)
        plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(df.note, bins=np.arange(0, 21, 2), density=True,
            color=bleu, edgecolor="white", label="Notes observées")
    if loi is not None:
        x = np.linspace(0, 20, 300)
        ax.plot(x, loi.pdf(x), color=orange, lw=2.5, label="Normale ajustée")
    ax.set_xticks(range(0, 21, 2))
    enregistrer("notes.png", "Répartition des notes", "Note sur 20", "Densité")

    fig, ax = plt.subplots(figsize=(8, 4))
    x = np.arange(len(tableau))
    ax.bar(x - .2, tableau.observe, .4, color=bleu, label="Groupe")
    ax.bar(x + .2, tableau.theorie, .4, color=orange, label="Poisson")
    ax.set_xticks(x, tableau.absences)
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    enregistrer("absences.png", "Absences sur la même période", "Absences", "Fréquence")

    fig, ax = plt.subplots(figsize=(8, 4))
    n = len(df)
    k = np.arange(n + 1)
    admis = (df.reussite == "Oui").sum()
    ax.bar(k, binom.pmf(k, n, p), color=bleu, label=f"Binomiale (p = {p:.0%})")
    ax.axvline(admis, color=orange, lw=2, label=f"{admis} admis observés")
    largeur = 4 * np.sqrt(n * p * (1 - p))
    ax.set_xlim(max(-1, min(admis - 2, n*p - largeur)), min(n+1, max(admis + 2, n*p + largeur)))
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    enregistrer("admissions.png", "Probabilité de chaque effectif admis", "Nombre d’admis", "Probabilité")
