from pathlib import Path
from src.donnees import generer, lire
from src.probabilites import poisson_absences, admissions, normale
from src.graphiques import tracer

RACINE = Path(__file__).resolve().parent
P = 0.70  # Hypothèse pédagogique, modifiable.


def main():
    fichier = RACINE / "data/etudiants.csv"
    sortie = RACINE / "resultats"
    sortie.mkdir(exist_ok=True)
    if not fichier.exists():
        generer(fichier)
    df, rejets = lire(fichier, sortie)

    notes = df.note
    stats = notes.agg(["mean", "median", "min", "max"])
    stats.index = ["Moyenne", "Médiane", "Minimum", "Maximum"]
    stats["Écart-type"] = notes.std(ddof=0)
    stats.to_csv(sortie / "statistiques.csv", header=["Note sur 20"])

    tableau = poisson_absences(df.absences)
    tableau.to_csv(sortie / "poisson.csv", index=False)
    ecarts = (tableau.observe - tableau.theorie).abs()
    classe = tableau.absences[ecarts.idxmax()]
    admis = int((df.reussite == "Oui").sum())
    loi, conclusion = normale(notes)
    tracer(df, tableau, loi, P, sortie)

    rapport = f"""# Analyse des résultats du groupe

Sur {len(df)+rejets} lignes, {rejets} ont été écartées. L’analyse porte sur {len(df)} étudiants.
Le seuil d’admission retenu est de 10/20.

## Notes

La moyenne vaut {notes.mean():.2f}/20 et la médiane {notes.median():.2f}/20.
Les notes vont de {notes.min():.1f} à {notes.max():.1f}. L’écart-type du groupe vaut {stats.iloc[-1]:.2f} points.

{conclusion}

![Histogramme des notes](notes.png)

## Absences

La loi de Poisson suppose un rythme stable et des événements indépendants sur une même durée.
On estime λ par la moyenne de {df.absences.mean():.2f} absences par étudiant.
Le plus grand écart absolu entre fréquence observée et probabilité théorique vaut {100*ecarts.max():.2f} points de pourcentage pour la catégorie « {classe} ».
Cette comparaison descriptive ne vérifie pas l’indépendance.

![Comparaison des absences](absences.png)

## Admissions

On suppose les réussites indépendantes et de même probabilité.
{admissions(len(df), admis, P)}

![Distribution binomiale](admissions.png)

## Limites

Le CSV fourni est simulé. Son générateur utilise déjà une loi de Poisson pour les absences.
Un bon ajustement sur ces données ne permet donc pas de conclure pour une classe réelle.
"""
    (sortie / "rapport.md").write_text(rapport, encoding="utf-8")
    print(tableau.round(4).to_string(index=False))
    print(rapport)


if __name__ == "__main__":
    main()
