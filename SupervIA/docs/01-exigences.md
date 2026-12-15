### SupervIA - Exigences

## Acteurs

- Les opérateurs: ce sont eux qui intéragissent avec les machines
- Chef d'équipe: Planifie le travail
- Responsable de production: S'assure du bon fonctionnement de l'usine
- Maintenance: Reçoit les alertes et réalise les réparations
- DSI: s'assure du bon respect des consigne de sécurité informatique
- MES: pilote l'atelier en temps réel
- ERP: gestion globale de l'entreprise

## Exigences fonctionnelles

| Exigence fonctionnelle                                                                                                                                                                                                                                | MOSCOW |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----: |
| Le futur système doit permettre la visualisation en temps réel l'état de fonctionnement de chaque automate sur chaque ligne                                                                                                                           |   M    |
| Le futur système doit permettre la visualisation en temps réel de l'état de fonctionnement des lignes                                                                                                                                                 |   M    |
| Le futur système doit permettre de consulter le taux de rendement synthétique de chaque ligne                                                                                                                                                         |   M    |
| Le futur système doit autoriser les machines à être dans seulement 3 état: Marche lorsque celle-ci est démarré et fonctionne, arret lorsque celle-ci est eteinte de manière planifiée et défaut lorsque la machine s'est éteinte à cause d'une erreur |   M    |
| Le futur système doit permettre de consulter l'état de fonctionnement d'un automate sur les 30 derniers jours                                                                                                                                         |   S    |

| Le futur système doit envoyer des alertes aux chefs d'équipes lorsqu'une machine d'une ligne est arrété depuis plus de 5 minutes, via sms sur leur téléphone pro  
 | M |

## Scénarios de qualité

1. Le responsable de production s'authentifie au système lors d'une journée de travail normale pour voir l'état de fonctionnement des lignes. Le système une fois la validation des identifiants le dirige sur le tableau de bord en moins de 1 secondes et les données sont affichées sur le tableau de bord en moins de 1.5 secondes.

2. Un automate de production à un capteur défectueux et celui renvoit des données extrèmement fausse au système. Lorsque le système constate un comportement similaire sur une durée d'au moins 15 minutes, une alerte par SMS est envoyés sur les téléphones mobiles pro des chefs d'équipes.

3. Un chef d'équipe s'authentifie au système lors d'une maintenance préventive des automate. Une fois authentifié par le système, il sélectionne dans un tableau un automate d'une ligne, et est redirigé sur une page qui contient les dernières pannes qu'a subit l'automate en moins de 300ms si l'automate à subit moins de 15 pannes, sinon en moins d'une seconde.

## Arbre d'utilité qualité

### Performance et robustesse

#### Temps de réponse (Authentification et navigation)

Le responsable de production s'authentifie en journée normale, après validation, il accède au tableau de bord en moins d'1 seconde et les données de fonctionnement en temps réelle des lignes s'affiche en moins de 1.5 secondes.
Importance métier: M
Difficulté technique: M

#### Temps de réponse (Requêtes d'historiques)

Lors d'une maintenance préventive, le chef d'équipe sélectionne un automate. L'historique s'affiche en moins de 300ms si l'automate à subit moins de 15 pannes et moins d'une seconde au dela.
Importance métier: M
Difficulté technique: M

### Fiabilité et disponibilité (alerting et supervision)

#### Réactivité des alertes opérationnelles

Lorsqu'un automate tombe en statut défaut depuis plus de 15 minutes, le système doit router et distribuer une alerte SMS sur le téléphone pro du chef d'équipe en moins de 30 secondes.
Importance métier:H
Difficulté technique: B

#### Traitement et filtrage des données Iot

Un capteur d'un automate devient défectueux et envoit des données abérrante. Le système filtre le bruit, valide et consigne l'anomalie sur une durée de 15 minutes, puis déclenche l'envoi du SMS d'alerte au téléphone pro du chef d'équipe
Importance métier: H
Difficulté technique: H

### Sécurité et intégrité

#### Contrôle d'accès et isolation des profils

Un opérateur ou un acteur externe tente d'accéder aux fonctionnalités de planification de chef d'équipe ou de configuration du DSI. Le système bloque l'action et journalise l'évènement.
Impact métier: H
Difficulté technique: M

#### Interopérabilité

Le changement d'état des automate ainsi que le TRS doivent être transmit au MES et à l'ERP en temps réel pour assurer le pilotage global sans désynchronisation de l'atelier
Importance métier:H
difficulté technique: H

## Matrice de priorisation des scénario de qualité

| Attribut de qualité | Raffinement                                               | Importance métier | difficulté technique |
| ------------------- | --------------------------------------------------------- | :---------------: | :------------------: |
| Performance         | Chargement du dashboard initial                           |         H         |          M           |
| Fiabilité           | Filtrage des capteurs défectueux sur 15 minutes           |         H         |          H           |
| Performance         | Requêtes d'historique des pannes il y a moins de 30 jours |         M         |          M           |
| Fiabilité           | Alerte SMS suite à un arret supérieur à 15 minutes        |         H         |          B           |
| Sécurité            | Respect des éxigences DSI                                 |         H         |          M           |
| Inter-opérabilité   | Communication entre SupervIA et le MES et ERP             |         H         |          H           |
