# Rétrospective

## Partie A : rétrospective de sprint (séance 3, une demi-page)

### Faits

| US prévues | US terminées | Points prévus | Points réalisés (vélocité) |
|---|---|---|---|
|3 (US-01, US-02, US-06) | 3 | 18 | 18 |

### Start / Stop / Continue

Chacun écrit **seul 1 idée par colonne**, puis mise en commun.

| Start (commencer à faire) | Stop (arrêter de faire) | Continue (continuer à faire) |
|---|---|---|
| Mieux répartir les tâches dès le début du sprint | Attendre trop longtemps avant d'intégrer les différentes parties du code | Communiquer régulièrement sur l'avancement du projet |
|Définir plus précisément les tâches avant de commencer leur développement | Développer certaines fonctionnalités sans suffisamment anticiper leur intégration | S'entraider et partager les connaissances en cas de difficulté |

### Actions pour le sprint suivant (2 maximum)

| # | Action concrète et vérifiable | Comment saura-t-on qu'elle a été faite ? |
|---|---|---|
| 1 | Répartir les tâches entre les deux membres dès le début du sprint. | Chaque tâche possède un responsable identifié. |
| 2 | Intégrer régulièrement le code et exécuter les tests. |Les modifications sont intégrées et les tests passent avant la fin du sprint. |

---

## Partie B : rétrospective de fin de projet (séance 4, 3 questions)

### 1. Estimation et réalité (3 US)

| US | Estimation (points) | Temps réel passé | Commentaire |
|---|---|---|---|
|US-01 : Chargement du backlog JSON |5 |Environ 2 h |Fonctionnalité relativement simple à mettre en place, avec une gestion de l'importation des données. |
|US-02 : Vote à l'aveugle, révélation et revote| 5 | Environ 3 h |Demande une gestion correcte des votes et de leur affichage afin de garantir leur confidentialité avant la révélation. |
|US-06 : Sauvegarde, reprise et export |8 |Environ 5 h |Fonctionnalité plus complexe nécessitant de conserver l'état de la session et de récupérer les résultats. |

Conclusion sur l'estimation en difficulté (2 lignes) : Les estimations en points donnent une indication de la complexité des fonctionnalités, mais ne permettent pas toujours de prévoir précisément le temps nécessaire au développement. Les fonctionnalités impliquant la gestion des données et de l'état de l'application peuvent demander davantage de travail que prévu.

### 2. Une pratique

Parmi la programmation par paires, les tests écrits avant le code, l'intégration continue et la revue croisée : **laquelle vous a été la plus utile, laquelle vous a le plus gênés ?** Pourquoi, avec un exemple précis de votre projet (3 lignes) : La pratique qui nous a été la plus utile est la revue croisée du code, car elle permettait de vérifier le travail de l'autre, de repérer des erreurs et de mieux comprendre l'ensemble du projet. À l'inverse, la programmation par paires nous a parfois semblé moins efficace, car elle mobilisait les deux personnes sur une même tâche alors que certaines fonctionnalités pouvaient être développées séparément.

### 3. L'IA

- Tâches où elle a fait gagner du temps, et tâches où elle en a fait perdre (d'après `AI_LOG.md`) : Claude nous a fait gagner du temps pour la création d'une partie de l'interface Streamlit et la recherche de solutions pour corriger certains bugs. En revanche, la génération des tests a parfois été contre-productive, car de nombreuses propositions ne correspondaient pas à nos besoins et ont nécessité des corrections ou ont été rejetées
- Nombre de propositions rejetées ou corrigées : Plusieurs propositions, principalement concernant les tests. Le nombre exact n'a pas été comptabilisé
- Ce que nous ferions différemment : Nous donnerions davantage de contexte à l'IA avant de lui demander de générer du code ou des tests. Nous vérifierions également plus systématiquement chaque proposition avant de l'intégrer au projet, afin d'éviter de perdre du temps à corriger des éléments inadaptés