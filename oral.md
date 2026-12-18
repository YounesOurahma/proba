# Présentation orale du groupe simulé

Nous avons utilisé Python pour analyser les notes, les absences et le temps de révision de 100 étudiants fictifs. Nous avons vérifié les identifiants, les valeurs manquantes et la cohérence entre chaque note et la décision d’admission. Les 100 lignes sont valides.

## Montrer notes.png

La moyenne est de 11,53 sur 20. La moitié du groupe a obtenu au moins 11,75. L’histogramme présente un sommet entre 12 et 14 et les effectifs diminuent de chaque côté. Malgré une légère asymétrie, une courbe en cloche donne une approximation raisonnable. Elle estime à 12,43 % la part des notes supérieures à 15. Nous en observons 11 %.

## Montrer absences.png

Nous observons en moyenne 1,95 absence par étudiant. Les barres sont assez proches. L’écart le plus marqué concerne trois absences, avec 21 % observés contre environ 17,58 % prévus. Cet accord est attendu car nous avons simulé les absences avec une loi de Poisson.

## Montrer admissions.png

Nous avons choisi une probabilité de réussite de 70 % avant l’analyse. Sur 100 étudiants, nous attendions donc 70 admis. Nous en comptons 68, ce qui reste dans l’intervalle prévu de 61 à 79. Un seul groupe ne suffit pas pour confirmer ce modèle. On pourrait refaire la comparaison sur plusieurs promotions anonymisées.
