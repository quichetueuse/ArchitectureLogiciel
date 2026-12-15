# Exercice 1.3

## Responsabilités mélangées

Le script Réalises 4 actions:

- Lecture des valeurs de l'automate
- Calcul du taux de rendement synthétique
- Insertion des valeurs dans une base de données
- Envoi d'un mail d'alerte

## Découpage

Le script serait découpé en 4 modules:

- MachinerySensorReader (s'occupe de la lecture des valeurs d'un automate)
- TRSCalculator (S'occupe de calculer le rendement)
- DatabaseManager (s'occupe des intéractions avec la base de données)
- EmailSender (s'occupe de l'envoi des email)

## Dépendance

| Module                | Dépendances                          |
| --------------------- | ------------------------------------ |
| MachinerySensorReader | aucune                               |
| TRSCalculator         | MachinerySensorReader                |
| DatabaseManager       | MachinerySensorReader, TRSCalculator |
| EmailSender           | DatabaseManager                      |
