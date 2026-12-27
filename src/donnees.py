"""Simulation reproductible et contrôle des lignes du CSV."""
import numpy as np
import pandas as pd


def generer(fichier, n=100):
    rng = np.random.default_rng(42)
    heures = rng.uniform(1, 12, n).round(1)
    absences = rng.poisson(2, n)
    # Le bruit représente les autres facteurs qui influencent la note.
    notes = 9 + 0.55 * heures - 0.4 * absences + rng.normal(0, 2.6, n)
    notes = notes.clip(0, 20).round(1)
    table = pd.DataFrame({
        "id": [f"E{i:03d}" for i in range(1, n + 1)],
        "note": notes, "absences": absences, "revision_h": heures,
        "reussite": np.where(notes >= 10, "Oui", "Non")
    })
    fichier.parent.mkdir(exist_ok=True)
    table.to_csv(fichier, index=False)


def lire(fichier, dossier):
    brut = pd.read_csv(fichier, dtype=str, skipinitialspace=True)
    print(len(brut), "observations. Variables :", list(brut))
    df = brut.apply(lambda col: col.str.strip()).replace("", np.nan)
    print("Valeurs manquantes par colonne :\n", df.isna().sum())
    for nom in ["note", "absences", "revision_h"]:
        df[nom] = pd.to_numeric(df[nom], errors="coerce")

    # On conserve les lignes écartées avec leurs motifs pour vérification.
    controles = pd.DataFrame({
        "identifiant absent ou dupliqué": df.id.isna() | df.id.duplicated(False),
        "note invalide": ~df.note.between(0, 20),
        "absences invalides": ~(df.absences.ge(0) & df.absences.mod(1).eq(0)),
        "durée invalide": ~(df.revision_h.ge(0) & np.isfinite(df.revision_h)),
        "réussite incohérente": df.reussite.fillna("") != np.where(df.note >= 10, "Oui", "Non")
    })
    rejet = controles.any(axis=1)
    brut["motif"] = [", ".join(controles.columns[ligne]) for ligne in controles.values]
    brut[rejet].to_csv(dossier / "rejets.csv", index=False)
    propre = df[~rejet].copy()
    propre["absences"] = propre.absences.astype(int)
    propre.to_csv(dossier / "etudiants_valides.csv", index=False)
    if len(propre) < 3:
        raise ValueError("Il faut au moins trois lignes valides. Consulter rejets.csv.")
    return propre, int(rejet.sum())
