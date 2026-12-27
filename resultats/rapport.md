# Analyse des résultats du groupe

Sur 100 lignes, 0 ont été écartées. L’analyse porte sur 100 étudiants.
Le seuil d’admission retenu est de 10/20.

## Notes

La moyenne vaut 11.53/20 et la médiane 11.75/20.
Les notes vont de 3.4 à 19.7. L’écart-type du groupe vaut 3.01 points.

Part des notes > 15 observée : 11.00%. Shapiro-Wilk donne p = 0.612. Le test ne rejette pas la normalité. Vérifier aussi la forme de l’histogramme. Sous cette approximation, P(note > 15) = 12.43%. La courbe normale peut dépasser les bornes de notation.

![Histogramme des notes](notes.png)

## Absences

La loi de Poisson suppose un rythme stable et des événements indépendants sur une même durée.
On estime λ par la moyenne de 1.95 absences par étudiant.
Le plus grand écart absolu entre fréquence observée et probabilité théorique vaut 3.42 points de pourcentage pour la catégorie « 3 ».
Cette comparaison descriptive ne vérifie pas l’indépendance.

![Comparaison des absences](absences.png)

## Admissions

On suppose les réussites indépendantes et de même probabilité.
Pour p = 70%, on attend 70.0 admis. Les 68 admis observés se situent dans l’intervalle central à 95 % [61, 79]. La probabilité de compter exactement 68 admis vaut 7.761%. Celle d’en compter au moins 68 vaut 71.07%.

![Distribution binomiale](admissions.png)

## Limites

Le CSV fourni est simulé. Son générateur utilise déjà une loi de Poisson pour les absences.
Un bon ajustement sur ces données ne permet donc pas de conclure pour une classe réelle.
