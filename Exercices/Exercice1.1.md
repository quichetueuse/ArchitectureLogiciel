# Exercice 1.1

## Exigences non classées

1. Le système affiche en temps réel le débit de chacune des 6 pompes de relevage.
2. Les données de production doivent rester hébergées sur le site de la station.
3. Un opérateur doit pouvoir trouver une alarme active en moins de 3 clics.
4. La solution réutilise les automates Schneider M580 déjà installés.
5. Le système génère chaque mois le rapport réglementaire de qualité de l'eau destiné à l'ARS.
6. Le tableau de bord se met à jour en moins de 2 secondes après un changement d'état d'une pompe.
7. Seuls les techniciens habilités peuvent modifier les seuils d'alarme.
8. Le projet doit être mis en service avant le 1er juin, date de la période de forte consommation.
9. Le système envoie un SMS à l'agent d'astreinte lorsque le niveau du réservoir passe sous 20 %.
10. La supervision doit rester disponible 99,9 % du temps sur une année.
11. Toutes les modifications de consigne sont tracées avec leur auteur et leur horodatage.
12. Le budget d'investissement est plafonné à 80 000 €.
13. Il doit être possible d'ajouter un nouveau capteur de turbidité sans arrêter la supervision.
14. Le système calcule la consommation électrique journalière de chaque pompe.
15. L'interface doit être utilisable par un agent ganté sur une tablette durcie.

## Classement

| Fonctionnelle   | Non fonctionnelle       | Contrainte  |
| --------------- | ----------------------- | ----------- |
| 1, 15, 5, 9, 14 | 3, 6, 7, 10, 11, 13, 15 | 12, 2, 4, 8 |

## ISO 25010

| Exigence | Caractéristique             |
| -------- | --------------------------- |
| 1        | Adéquation fonctionnelle    |
| 2        | **Sécurité**                |
| 3        | Capacité d'intéraction      |
| 4        | **Compatibilité**           |
| 5        | Adéquation fonctionnelle    |
| 6        | Efficacité des performances |
| 7        | Sécurité                    |
| 8        | **aucun**                   |
| 9        | Efficacité des performances |
| 10       | Fiabilité                   |
| 11       | Sécurité                    |
| 12       | **aucun**                   |
| 13       | Flexibilité                 |
| 14       | Adéquation fonctionnelle    |
| 15       | Capacité d'intéraction      |
