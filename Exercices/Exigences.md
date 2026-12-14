# Exigences -Eau

## Exercice 1.1

# Exigences non classées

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

### Classement

| Fonctionnelle   | Non fonctionnelle       | Contrainte  |
| --------------- | ----------------------- | ----------- |
| 1, 15, 5, 9, 14 | 3, 6, 7, 10, 11, 13, 15 | 12, 2, 4, 8 |

### ISO 25010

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

## Exercice 1.2

### Exigences floues

1. Le système doit être rapide.
2. Le système doit être disponible.
3. Il doit être facile d'ajouter une machine
4. Le système doit être sécurisé.

### Reformulation

1. La réalisation d'une action sur l'interface par un opérateur ne doit pas prendre plus d'une seconde pour se réaliser.
2. Sur 1 an, le système doit être hors service que 12 heures maximum.
3. L'interface utilisateur doit permettre l'ajout simple dans l'interface d'une nouvelle machine industrielle.
4. L'accès à l'interface utilisateur doit être sécurisé par un système d'authentification.

## Exercice 1.3

### Responsabilités mélangées

Le script Réalises 4 actions:

- Lecture des valeurs de l'automate
- Calcul du taux de rendement synthétique
- Insertion des valeurs dans une base de données
- Envoi d'un mail d'alerte

### Découpage

Le script serait découpé en 4 modules:

- MachinerySensorReader (s'occupe de la lecture des valeurs d'un automate)
- TRSCalculator (S'occupe de calculer le rendement)
- DatabaseManager (s'occupe des intéractions avec la base de données)
- EmailSender (s'occupe de l'envoi des email)

### Dépendance

| Module                | Dépendances                          |
| --------------------- | ------------------------------------ |
| MachinerySensorReader | aucune                               |
| TRSCalculator         | MachinerySensorReader                |
| DatabaseManager       | MachinerySensorReader, TRSCalculator |
| EmailSender           | DatabaseManager                      |

## Exercice 1.4

### Disponibilité globale

Disponibilité de la passerelle: 99.99%
Disponibilité d'un broker: 99.95%
Disponibilité d'une api: 99.99%
Disponibilité d'une base de données: 99.99%

Disponibilité global : 99.99 \* 99.95 \* 99.99 \* 99.95 = 99.88% par ans (soit seulement 105 heures d'indisponibilité par an)

Dans le cas ou la base est redondée, cela change quelque chose uniquement si la base est concerné par les pannes, dans ce cas celle-ci passe à 99.99% de disponibilité, ce qui donne 99.92 en disponibilité globale
