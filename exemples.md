# Atelier – Initiation au développement assisté par l'IA générative

L'objectif est de faire découvrir progressivement les capacités d'un assistant de développement IA, depuis la génération de code jusqu'à la création d'agents spécialisés, en passant par l'analyse, la correction et l'automatisation.

## 1. Cinq scénarios de développement

Les scénarios sont volontairement simples et peu détaillés afin de laisser les participants expérimenter le dialogue avec l'IA.

### Scénario 1 – Gestionnaire de tâches
Créer une application web permettant d'ajouter, de modifier et de supprimer des tâches.  
Permettre de définir des priorités, de filtrer les tâches et de conserver les données localement.

### Scénario 2 – Gestionnaire de dépenses
Développer une application permettant de saisir des dépenses avec une date, un montant et une catégorie.  
Afficher le total des dépenses et leur répartition sous forme de graphiques interactifs.

### Scénario 3 – Jeu de quiz
Créer un jeu de quiz proposant des questions à choix multiples sur une thématique au choix.  
Ajouter un chronomètre, un calcul du score et un historique des meilleures performances.

### Scénario 4 – Analyseur de fichiers CSV
Créer un outil permettant d'importer un fichier CSV et d'afficher son contenu dans un tableau interactif.  
Permettre de rechercher, trier, filtrer les données et générer quelques statistiques descriptives.

### Scénario 5 – Tableau de bord système
Développer un script PowerShell permettant de collecter les principales informations d'un ordinateur Windows.  
Générer un rapport HTML présentant les informations système, l'utilisation des ressources et les espaces disques.

---

## 2. Plan de construction des expérimentations

Je recommande de conserver **le même projet tout au long des expérimentations** pour permettre aux participants de constater l'évolution des capacités de l'IA.

| Étape | Expérimentation | Objectif pédagogique | Durée |
|---|---|---|---:|
| 1 | Création d'un projet de zéro | Découvrir la génération de code | 15 min |
| 2 | Analyse d'un projet existant | Comprendre le contexte et l'architecture | 10 min |
| 3 | Modification fonctionnelle | Apprendre à formuler une demande d'évolution | 15 min |
| 4 | Détection et correction de bugs | Expérimenter le débogage assisté | 15 min |
| 5 | Refactorisation du code | Améliorer la qualité et la maintenabilité | 10 min |
| 6 | Génération de tests | Découvrir la validation automatisée | 15 min |
| 7 | Génération de documentation | Automatiser la documentation technique | 10 min |
| 8 | Création d'instructions persistantes | Personnaliser le comportement de l'IA | 15 min |
| 9 | Création d'un Skill | Capitaliser sur une procédure réutilisable | 20 min |
| 10 | Création d'un agent spécialisé | Déléguer une mission à une IA spécialisée | 20 min |
| 11 | Collaboration multi-agents | Orchestrer plusieurs expertises | 20 min |
| 12 | Industrialisation du projet | Préparer la livraison de l'application | 15 min |
| | **Durée totale** | | **3 h** |

---

## 3. Déroulé détaillé avec exemples de prompts

### Phase 1 – Découvrir les capacités de génération

#### Expérimentation 1 – Créer un projet de zéro

Demander aux participants de sélectionner un scénario et de le soumettre directement à l'IA.

> Crée une application correspondant au besoin suivant. Avant de commencer le développement, propose-moi une architecture simple et un plan de réalisation. Privilégie des technologies faciles à installer et à utiliser.

**À observer**

- Les questions de clarification.
- Les choix technologiques.
- La création des fichiers et des dossiers.
- L'autonomie de l'assistant.
- Le résultat de la première génération.

#### Expérimentation 2 – Analyser un projet existant

Ouvrir une nouvelle conversation ou échanger les projets entre participants.

> Analyse l'intégralité de ce projet sans modifier aucun fichier. Explique-moi son fonctionnement, son architecture, ses dépendances et identifie les principales pistes d'amélioration.

**À observer** — La capacité de l'IA à comprendre un projet sans connaître l'historique de sa création.

#### Expérimentation 3 – Faire évoluer le projet

> Ajoute une fonctionnalité d'export des données au format CSV. Identifie préalablement les fichiers concernés et veille à préserver les fonctionnalités existantes.

**À observer** — La gestion du contexte, les modifications ciblées et les éventuelles régressions.

---

### Phase 2 – Améliorer et fiabiliser le code

#### Expérimentation 4 – Détecter et corriger un bug

Le formateur introduit volontairement une anomalie dans le projet.

> Une fonctionnalité de l'application ne fonctionne plus correctement. Reproduis le problème, identifie sa cause, explique-la puis propose et applique une correction. Vérifie ensuite son fonctionnement.

**À observer** — La démarche de diagnostic et la distinction entre hypothèse et problème effectivement constaté.

#### Expérimentation 5 – Refactoriser le code

> Analyse la qualité du code et propose une refactorisation permettant de réduire les duplications, d'améliorer la lisibilité et de faciliter la maintenance, sans modifier le comportement fonctionnel.

**À observer** — La capacité de l'IA à améliorer un développement existant.

#### Expérimentation 6 – Générer des tests automatisés

> Identifie les fonctionnalités critiques de l'application. Crée des tests automatisés couvrant les cas nominaux, les cas limites et les erreurs de saisie. Exécute les tests et présente les résultats.

**À observer** — La pertinence des tests et la différence entre des tests générés et des tests réellement exécutés.

#### Expérimentation 7 – Documenter le projet

> Génère un fichier README.md comprenant une présentation du projet, les prérequis, les instructions d'installation, des exemples d'utilisation et une description de l'architecture.

**À observer** — La capacité de l'IA à produire une documentation adaptée à différents publics.

---

### Phase 3 – Personnaliser l'assistant IA

#### Expérimentation 8 – Créer des instructions persistantes

Faire créer un fichier d'instructions de projet, par exemple `AGENTS.md` dans un environnement compatible.

> Crée un fichier AGENTS.md afin de définir les conventions de développement que tu devras respecter lors de tes prochaines interventions sur ce projet.

Exemple de contenu attendu :

```markdown
# Instructions de développement

## Langue
- Répondre en français.
- Rédiger les commentaires en français.

## Développement
- Privilégier les solutions simples.
- Utiliser des noms de variables explicites.
- Éviter les dépendances inutiles.

## Qualité
- Tester systématiquement les modifications.
- Mettre à jour la documentation.
- Préserver les fonctionnalités existantes.

## Communication
- Présenter un plan avant toute modification majeure.
- Résumer les fichiers modifiés.
- Signaler les tests non exécutés.
```

**Exercice complémentaire** — Ouvrir une nouvelle conversation et vérifier si les instructions sont respectées.

#### Expérimentation 9 – Créer un Skill

Un Skill permet de formaliser une procédure réutilisable que l'assistant peut appliquer lorsqu'elle est pertinente.

> Crée un Skill nommé « revue-de-code » permettant de réaliser systématiquement une analyse de la qualité du code, de la lisibilité, des performances et de la maintenabilité. Le résultat doit être présenté sous forme de rapport Markdown avec des recommandations priorisées.

Exemples d'autres Skills à expérimenter :

- Génération de documentation.
- Création de tests unitaires.
- Génération d'un changelog.
- Vérification des conventions de nommage.
- Préparation d'une nouvelle version.

**À observer** — La réutilisation d'une expertise sans devoir reformuler toute la procédure.

#### Expérimentation 10 – Créer un agent spécialisé

> Crée un agent spécialisé dans l'assurance qualité logicielle. Sa mission consiste à analyser les modifications, identifier les risques de régression, créer des tests et produire un rapport de validation. Il ne doit pas modifier le code applicatif.

**À observer**

- La spécialisation de l'agent.
- La définition de son périmètre d'intervention.
- Les outils et permissions disponibles.
- Son degré d'autonomie.
- La qualité de son compte rendu.

---

### Phase 4 – Découvrir le développement agentique

#### Expérimentation 11 – Faire collaborer plusieurs agents

Dans un environnement prenant en charge les sous-agents, constituer une équipe virtuelle.

| Agent | Responsabilité |
|---|---|
| 🏗️ Architecte | Analyser et concevoir les évolutions |
| 💻 Développeur | Implémenter les fonctionnalités |
| 🧪 Testeur | Créer et exécuter les tests |
| 🔍 Relecteur | Vérifier la qualité du code |
| 📝 Documentaliste | Maintenir la documentation |
| 🎯 Orchestrateur | Coordonner les interventions |

Exemple de prompt :

> Organise le développement d'une nouvelle fonctionnalité en déléguant les différentes tâches à des agents spécialisés. Définis leurs responsabilités, leurs dépendances et leurs livrables. Coordonne leurs travaux et produis un bilan final.

```mermaid
flowchart TD
    U[Utilisateur] --> O[Agent orchestrateur]
    O --> A[Architecte]
    A --> D[Développeur]
    D --> T[Testeur]
    D --> R[Relecteur]
    D --> M[Documentaliste]
    T --> V[Validation finale]
    R --> V
    M --> V
    V --> L[Livraison]
```

**À observer** — La délégation, la coordination, la gestion des dépendances et la consolidation des résultats.

#### Expérimentation 12 – Industrialiser le projet

> Prépare ce projet pour une première livraison. Vérifie son fonctionnement, exécute les tests disponibles, complète la documentation, crée un fichier CHANGELOG.md et génère une archive distribuable avec les instructions d'installation.

**À observer** — La capacité de l'IA à prendre en charge une succession de tâches jusqu'à la livraison.

---

## 4. Faire comprendre les différents niveaux de personnalisation

C'est, à mon sens, l'un des points pédagogiques les plus importants de cette formation.

| Concept | Question à laquelle il répond | Exemple |
|---|---|---|
| **Prompt** | Que dois-tu faire maintenant ? | Ajoute une fonctionnalité |
| **Contexte** | Sur quoi travailles-tu ? | Les fichiers du projet |
| **Instructions** | Quelles règles dois-tu respecter ? | AGENTS.md |
| **Skill** | Comment réaliser cette opération ? | Procédure de revue de code |
| **Agent** | Quel rôle dois-tu assurer ? | Expert en assurance qualité |
| **MCP** | À quels outils externes peux-tu accéder ? | GitHub, base de données |
| **Orchestration** | Comment coordonner les intervenants ? | Équipe d'agents spécialisés |
| **Automatisation** | Quand dois-tu intervenir ? | Revue quotidienne du projet |

Les modalités de configuration dépendent de l'assistant IA utilisé.

## 6. Ressources utiles

- [OpenAI Codex](https://developers.openai.com/codex/)
- [AGENTS.md – Format d'instructions pour les agents](https://agents.md/)
- [Agent Skills – Standard ouvert](https://agentskills.io/)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [GitHub Copilot](https://docs.github.com/fr/copilot)

**Ma recommandation pédagogique** — Commencer par une application HTML, CSS et JavaScript sans framework ni serveur pour les quatre premiers scénarios. Cela permet de limiter les problèmes d'installation et de concentrer la formation sur les interactions avec l'IA. Je conserverais le cinquième scénario PowerShell pour les participants ayant un profil administrateur système.

Je prévoirais également une sauvegarde Git à chaque étape afin de pouvoir visualiser les modifications produites par l'IA et revenir facilement à un état fonctionnel.

**Niveau de confiance**  
🟢🟢🟢🟢🟢🟢🟢🟢🟢⚪ **9/10** — Les durées sont indicatives et les expérimentations agentiques dépendront des capacités de l'environnement retenu.