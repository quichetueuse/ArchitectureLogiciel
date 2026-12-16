# Registre des risques - SupervIA

## Risques

| Description                                                                                                                         | Probabilité | Impact | piste de traitement                                                                                           |
| ----------------------------------------------------------------------------------------------------------------------------------- | :---------: | :----: | ------------------------------------------------------------------------------------------------------------- |
| Le module en charge d'envoyer les SMS est défectueux, une ligne à été arrété pendant 1 heure sans que personne ne s'en rende compte |      2      |   4    | Redondance                                                                                                    |
| Un attaquant récupère les identifiants du responsable de production et se connecte au système                                       |      2      |   3    | campagne de prévention contre le phishing / mise en place du moindre privilège                                |
| Les automates n'arrivent plus à envoyer les valeurs des capteurs au système, il n'y à plus de supervision en temps réel             |      1      |   3    | maintenance régulière des automates                                                                           |
| Un capteur défctueux envoit des données abérrante à très haute fréquence                                                            |      2      |   3    | Vérification régulière du bon fonctionnement des capteurs et mise en place d'un max bitrate sur la passerelle |
| Perte du cache sur les données des automates sur les dernière 15 minutes a cause d'une panne                                        |      3      |   3    | redondé le cache à un autre endroit                                                                           |
| Désynchronisation entre SupervIA et le MES / ERP                                                                                    |      2      |   2    | vérifier régulièrement l'état de la liaison                                                                   |
| Dépassement des 300ms lors du chargement de l'historique si un automate à très régulièrement des pannes                             |      3      |   1    | Sélectionner dans la base de données uniquement les derniers arrets sauf si l'utilisateur souhaite les voir   |
| Elevation de privilège d'un opérateur en vue chef d'équipe                                                                          |      3      |   2    | Gestion des privilèges strictes sur chaque endpoint de l'API + envoi au DSI chaque tentative échouée          |
