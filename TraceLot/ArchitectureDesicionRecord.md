# ADR - TraceLot

## Contexe

La fromagerie est une petite entreprise (2 batiment, 25 salariés) et doit déployer TraceLot, une solution permettant d'avoir un suivi complet du lait de sa réception à sa transformation en fromage jusqu'a l'expédition, avec des données d'affinage grâce à 30 capteurs MQTT.

## Containtes

### Organisationnelles et budgétaires

C'est une petite structure avec un budget limité sans aucune équipe dédiée à l'exploitation d'infrastructure complèxe.

### Exigence réglementaire critique

Retention des données sur 3 ans avec une capacité de rappel des lots en moins de 2 heures.

### Volumétrie maitrisé

Seulement 30 capteurs sont présents et peu de fromage au vu de la taille de l'entreprise sont produits.

## Options envisagées

### Architecture en microservices

Découpage par service indépendant, déployés séparément (Récupération des données, enregistrement, interface utilisateur, alertes).

### Architecture en monolithe

Une seule application déployable, mais structurée en interne en module métier fortement découplé (Collecte des capteurs, Production des lots, tracabilité et alerte, interface utilisateur) en communiquant via des interfaces internes claires.

## Décision

Je choissis l'architecture en monolithe pour TraceLot.

## Justification

### Adéquation avec le budget et la taille de l'équipe

Un monolithe évite le cout financier et humain lié au déploiement, à la supervision et à la maintenance d'une infrastructure complèxe (passerelle d'api, gestion des pannes réseaux entre services)

### Cohérence transactionnelle garantie

La tracabilité sanitaire impose un lien strict entre la provenance du lait, les étapes de fabrication et les lots expédiés. Une base de données unique garantie des transaction ACID, évitant les problèmes de cohérences à terme lors d'une recherche de lot.

### Performance plus que suffisante

Le fait d'avoir à traiter seulement 30 capteurs MQTT et peu de fromage représente une charge très faible qu'une application monolithe peut endurer sans forcer.

### Evolutivité maitrisée

Le découpage en module métier isole la logique de récupération MQTT de la logique de tracabilité, si un besoin d'isolation forte émerge plus tard, un module pourra être extrait sans refaire toute la solution.

## Conséquences

### Positives

#### Déploiement et sauvegarde simplifiée

Un seule "module" à déployer et une seule base de données à sauvegarder de manière simple et fiable pendant 3 ans.

#### Développement rapide

Pas de complexité inter-réseau, facilitant également les tests d'intégrations et le débogage.

#### Coût d'hébergement réduits

Une serveur unique (avec sauvegarde) suffit amplement.

### Négatives

#### Discipline d'architecture requises

Sans rigueur dans le code, les modules risquent de s'interconecter de facon anarchique. Il faut imposer des règles strictes de dépendances entre les modules.

#### Déploiement global

Toute mise à jour sur un seule module de la solution force le redéploiement de celle-ci (même si au vue de la taille de l'entreprise cela ne représente qu'un faible impact)
