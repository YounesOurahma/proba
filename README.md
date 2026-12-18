# Statistiques et probabilités avec Python

Ouvrir un terminal dans le dossier qui contient main.py. Python 3.10 ou plus récent est recommandé.

    python -m pip install -r requirements.txt
    python main.py

Sous Windows, si nécessaire, remplacer python par py. Sous Linux, utiliser python3.
Pour un environnement isolé sans sudo, exécuter au préalable
`python3 -m venv .venv` puis `source .venv/bin/activate` sous Linux.

## Lire le projet

1. Commencer par main.py qui enchaîne les étapes et calcule les statistiques.
2. Dans src/donnees.py, generer crée les données avec une graine fixe (42). lire contrôle chaque ligne. Les deux occurrences d’un identifiant dupliqué sont écartées. Les motifs figurent dans resultats/rejets.csv.
3. Dans src/probabilites.py, pmf(k) calcule P(X = k) et sf(k) calcule P(X > k). Pour obtenir P(X ≥ k), on utilise sf(k - 1). Les fréquences du tableau poisson.csv sont des proportions entre 0 et 1.
4. Dans src/graphiques.py, les figures sont enregistrées au format PNG. Ouvrir resultats/rapport.md avec l’aperçu Markdown de VS Code (Ctrl+Maj+V) pour les voir ensemble.
5. Utiliser oral.md pour présenter la simulation initiale. Adapter ses chiffres si le CSV change.

## Refaire l’analyse

Le programme conserve data/etudiants.csv s’il existe. Pour recréer l’exemple, renommer ce fichier et relancer main.py. Pour tester ses propres données, garder les cinq en-têtes, une virgule entre les champs, un point décimal et le codage UTF-8. Les notes vont de 0 à 20, les absences sont entières et positives ou nulles, les heures de révision sont positives ou nulles. La colonne reussite vaut Oui dès 10/20 et Non sinon.

Le dossier resultats est actualisé à chaque exécution réussie. Pour explorer une autre hypothèse de réussite, modifier P dans main.py avec une valeur entre 0 et 1. Le test de Shapiro-Wilk complète l’examen visuel de l’histogramme. Avant de retenir le modèle, vérifier la symétrie et la présence d’un seul sommet. L’écart-type descriptif est calculé avec le diviseur n.

Lancer les contrôles avec `python -m unittest`.
