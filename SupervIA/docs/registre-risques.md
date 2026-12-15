# Registre des risques - SupervIA

## Risques

| Description                                                                                                                         | Probabilité | Impact | piste de traitement                                                            |
| ----------------------------------------------------------------------------------------------------------------------------------- | :---------: | :----: | ------------------------------------------------------------------------------ |
| Le module en charge d'envoyer les SMS est défectueux, une ligne à été arrété pendant 1 heure sans que personne ne s'en rende compte |      2      |   4    | Redondance                                                                     |
| Un attaquant récupère les identifiants du responsable de production et se connecte au système                                       |      2      |   3    | campagne de prévention contre le phishing / mise en place du moindre privilège |
| Les automates n'arrivent plus à envoyer les valeurs des capteurs au système, il n'y à plus de supervision en temps réel             |      1      |   3    | maintenance régulière des automates                                            |
