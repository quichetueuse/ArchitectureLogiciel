# ADR - SupervIA

# Questions

## 1

Pour la solution supervIA, 3 type d'architectures s'offre à nous

### Architecture monolithique

Une application globale viendrait périodiquement intéroger les automates
pour récuperer les valeurs puis les enregistrer dans la base de données. Cette application serait également en charge de la notification d'anomalies sur un automate.

### Architecture évènementielle

Les automates viendrait automatique publier leurs valeurs de capteur sur via une passerelle sécurisé vers un brocker. Un autre composant viendrait faire l'analyse de ces valeurs pour détecter les machines avec des valeurs abérrantes ou non fonctionnelles.

### Architecture en microservices

Les fonctions métier seraient découpées en service, avec un service qui collecterait les données des automates et un autre qui viendrait formatter et filtrer ces mêmes données. Il y aurait également un service en charge d'envoyer les alertes par SMS et un autre pour calculer le TRS. Pour finir il y aurait également un service en charge de communiquer avec l'ERP d'entreprise.

## 2

Les scénarios critiques identifiées dans la matrices de priorisation sont:

- PERF1: Affichage du dashboard en 1.5 secondes (et redirection depuis la page d'authentification en moins d'1 seconde)
- PERF2 : Historique des pannes sur 30 jours en moins de 300ms ou inférieur à 1 seconde si plus de 15 pannes
- FIAB1: Alerte SMS en moins de 30 secondes après un arret / défaut d'une machine pendant plus de 15 minutes
- FIAB2: Filtrage des données abérrante d'un capteur défectueux sur une fenêtre de 15 minutes + alerte SMS
- SECU1: Contrôle d'accès stricte et logging des tentatives échouées
- INTEROP1: Synchro en temps réel des état entre supervIA et les MES ERP d'entreprise

| Critère ATAM         | Monolithe                                                                                                                                                        | Evènementielle                                                                                                                              | Microservices                                                                                                                                   |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| Point de sensibilité | Requêtes SQL couteuse sur al vérification des 15 minutes pour les automates (FIAB2) et lors de la recherche d'historique, les requêtes peuvent être trop grosses | Dimensionnement de la passerelle pour pouvoir récupérer les données des capteurs (PERF1)                                                    | Multiplication des appels réseaux ce qui dégrade les temps de chargements (PERF1) Cohérence distribuée lors des envois vers l'ERP (INTEROP1)    |
| Compromis            | Facile à coder mais si l'ERP de l'entreprise est lent cela va ralentir tous le système (INTEROP1)                                                                | Permet d'absorber les pics de données des capteurs et de respecter la SLA des 300ms, au prix d'une solution plus complèxe à mettre en place | Bonne séparation (sécurité de chaque service, SECU1) mais le traitement des arrivés continue de données des capteurs n'est pas forcément adapté |
| Risques majeurs      | Bloquage du système à cause de l'ERP, SLA non respecter si les recherches se font en plus de 300ms                                                               | Perte de l'état actuelle (en cache depuis 15 minutes) des automates si un crash à lieu                                                      | Tempete de fausses valeurs (via HTTP) si un capteur devient fou (FIAB2)                                                                         |

## Contexte

SupervIA doit superviser en temps réel une 40aine d'automates (peuvent seuleme,nt avoir 3 états strictes (Marche, Arret, Défaut)). Il dooit également calculer le taux de rendements synthétique des 3 lignes supervisées et conserver 30 jours d'historique sur l'ensemble des données intérogable en moins de 300ms. La détection d'anomalie sur les capteurs et les automates et l'envoi de SMS d'alerte font également partie du périmètre d'action de la solution. La solution doit également synchroniser les données avec l'ERP et le MES de l'entreprise.

## Options envisagées

Monolithe: Rejeté puisque elle est incapable de gérer éfficacement les fenêtre d'anomalies de 15 minutes et est trop dépendant des performances de l'ERP.
Microservices: Rejeté car inadapté aux flux continue des capteurs et risque une saturation en cas de disfonctionnement d'un capteur.
Evènementielle: Retenu car la passerelle permet la récupération continue des données tout en assurant une supervision des automates et un filtrage sur celle-ci. Un système d'authentification permet également de sécuriser l'accès à la passerelle.

## Conséquences

### Positives

- Le dashboard charge en moins de 500ms grâce au cache présent sur la passerelle
- Le filtrage des données se fait sur la passerelle et ne sature pas la base de données
- Le MES et l'ERP récupère les données à leur rythme sans ralentir la solution

### Négatives

- Nécessite une certaines expertise quant à la mise en place de cette solution
- Complexité supplémentaire sur la solution
