# TraceLot - Exigences

## Contexte

Une fromagerie coopérative (2 ateliers, 25 salariés) doit tracer chaque lot de
lait jusqu'aux fromages expédiés : réception du lait, cuves de caillage, salle d'affinage
(température et hygrométrie suivies par 30 capteurs MQTT), conditionnement,
expédition. Elle doit pouvoir retrouver en moins de 2 h tous les lots concernés en cas
d'alerte sanitaire.
Principe. Chaque journée se termine par un exercice TraceLot de 20 à 30 min, à faire en
autonomie. Vos 8 productions forment un mini-dossier individuel, remis le jour 8 et pris en
compte dans votre note individuelle.
Attention. TraceLot ressemble à SupervIA (capteurs → collecte → stockage → restitution),
mais ses contraintes sont très différentes : petite structure, peu de budget, exigence
réglementaire forte, faible volume de données. Ne recopiez pas la solution de votre
équipe : justifiez des choix adaptés à ce contexte.

## Exigences fonctionnelles

1. Le futur système doit enregistrer pour une durée de 3 ans la provenance exacte du lait.
2. Le futur système doit enregister pour durée de 3 ans les informations éxactes des capteurs de temperature et d'hygrométrie.
3. Le futur système doit enregister pour durée de 3 ans les informations éxactes des lots produits.
4. Le futur système doit permettre la consultation sur une interface utilisateur la température et l'hygrométrie actuelle ainsi que les précedentes de la journée.
5. Le futur système doit permettre la consultation sur une interface utilisateur des lots produits depuis 3 ans.
