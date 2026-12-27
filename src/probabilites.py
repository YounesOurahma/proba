import numpy as np
import pandas as pd
from scipy.stats import poisson, binom, norm, shapiro


def poisson_absences(absences):
    # La dernière catégorie inclut toutes les valeurs à partir de 5.
    k = np.arange(5)
    lam = absences.mean()
    theorie = np.append(poisson.pmf(k, lam), poisson.sf(4, lam))
    effectifs = absences.clip(upper=5).value_counts().reindex(range(6), fill_value=0)
    return pd.DataFrame({
        "absences": ["0", "1", "2", "3", "4", "5+"],
        "effectif": effectifs.values,
        "observe": effectifs.values / len(absences),
        "theorie": theorie
    })


def admissions(n, admis, p):
    # p est fixé avant de lire les résultats pour éviter que np = admis par construction.
    loi = binom(n, p)
    bas, haut = loi.interval(0.95)
    position = "dans" if bas <= admis <= haut else "hors de"
    return (f"Pour p = {p:.0%}, on attend {loi.mean():.1f} admis. "
            f"Les {admis} admis observés se situent {position} l’intervalle central "
            f"à 95 % [{bas:.0f}, {haut:.0f}]. "
            f"La probabilité de compter exactement {admis} admis vaut {loi.pmf(admis):.3%}. "
            f"Celle d’en compter au moins {admis} vaut {loi.sf(admis - 1):.2%}.")


def normale(notes):
    # L’écart-type descriptif porte sur le groupe entier.
    mu, sigma = notes.mean(), notes.std(ddof=0)
    observe = (notes > 15).mean()
    if sigma == 0:
        return None, "Toutes les notes sont égales. La loi normale est inadaptée."
    valeur_p = shapiro(notes).pvalue
    texte = f"Part des notes > 15 observée : {observe:.2%}. Shapiro-Wilk donne p = {valeur_p:.3g}. "
    if valeur_p < 0.05:
        return None, texte + "Au seuil de 5 %, on rejette la normalité. On garde la fréquence observée."
    loi = norm(mu, sigma)
    return loi, texte + (
        "Le test ne rejette pas la normalité. Vérifier aussi la forme de l’histogramme. "
        f"Sous cette approximation, P(note > 15) = {loi.sf(15):.2%}. "
        "La courbe normale peut dépasser les bornes de notation.")
