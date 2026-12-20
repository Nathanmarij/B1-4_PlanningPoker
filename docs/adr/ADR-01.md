# ADR-xx : <Choix de Python, Streamlit et organisation du code>

> 8 à 12 lignes suffisent. ADR-01 : choix du langage et de l'organisation du code. ADR-02 : décisions sur les règles de validation.

- **Date** : 20/12/2026
- **Statut** : acceptée
- **Auteurs** : Nathan et Thibault
- **Liens** : US-01 à US-06

## Contexte

Nous devions développer une application de Planning Poker permettant d'importer un backlog, de gérer des sessions de vote et de sauvegarder les résultats. Nous souhaitions une solution simple à développer, adaptée à nos compétences et permettant de séparer la logique métier de l'interface.

## Options envisagées

1. **<Python avec Streamlit>** : permet de développer rapidement une interface web en Python, sans devoir créer un frontend séparé.
2. **<Python avec une interface HTML/CSS/JavaScript>** : offre davantage de liberté pour l'interface, mais demande davantage de développement et de configuration

## Décision

Nous avons choisi Python pour la logique métier et les tests, ainsi que Streamlit pour l'interface utilisateur, sur les conseils de Claude IA. Ce choix permet de conserver un environnement de développement principalement en Python et de simplifier la création de l'application web.

## Conséquences

- Positives : développement plus rapide, organisation claire entre logique métier, interface, tests et gestion des données.
- **Négatives** (ce que l'on accepte de perdre) : moins de liberté dans la personnalisation de l'interface qu'avec un frontend entièrement développé en HTML/CSS/JavaScript.
- Ce qui nous ferait revenir sur cette décision : des limitations importantes de Streamlit concernant l'ergonomie ou les fonctionnalités de l'application.