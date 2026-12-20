# ADR-xx : <Choix des règles de validation des votes>

> 8 à 12 lignes suffisent. ADR-01 : choix du langage et de l'organisation du code. ADR-02 : décisions sur les règles de validation.

- **Date** : 20/12/2026
- **Statut** : acceptée
- **Auteurs** : Nathan et Thibault
- **Liens** : US-03, US-04, US-05

## Contexte

L'application doit permettre aux participants d'estimer collectivement les fonctionnalités d'un backlog. Il était nécessaire de définir des règles permettant de déterminer quand une estimation pouvait être validée, notamment lorsque les participants ne donnaient pas tous la même valeur.

## Options envisagées

1. **<Une règle stricte uniquement>** : validation seulement lorsque tous les participants donnent exactement la même estimation. Simple, mais peut entraîner de nombreux revotes.
2. **<Deux règles sélectionnables>** : proposer une validation stricte et une validation par médiane afin de s'adapter aux situations de vote.

## Décision

Nous avons choisi de proposer deux règles de validation sélectionnables : la règle stricte, qui nécessite l'unanimité des votes, et la règle de médiane, qui retient la valeur médiane des estimations. Nous avons également prévu une règle d'unanimité pour le premier tour de vote.

## Conséquences

- Positives : les participants peuvent choisir une méthode adaptée à leur fonctionnement collectif. La médiane permet de trouver une estimation représentative en cas de désaccord.
- **Négatives** (ce que l'on accepte de perdre) :la présence de plusieurs règles rend la logique de validation et les tests plus complexes.
- Ce qui nous ferait revenir sur cette décision : des difficultés d'utilisation ou des résultats qui ne correspondent pas aux attentes des participants.