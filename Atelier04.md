# Atelier 4 — Utiliser un agent et une skill

Vous devez compléter la couverture des tests en utilisant un contrôleur fourni par le dépôt, sans lui déléguer d’écriture.

**Livrable attendu.** Une comparaison de deux recommandations pour un même cas, leur provenance et une preuve obtenue dans le terminal.

**Environnement.** Dossier personnel des ateliers, Python 3.12 sans paquet externe, Git 2, PowerShell 7 et Visual Studio Code avec Copilot connecté au compte de laboratoire. Utilisez uniquement des données simulées et des dossiers locaux autorisés. Les références en gras identifient chaque tâche en cas de blocage. Vous effectuez les contrôles vous-même.

## 1. Préparer une copie indépendante

### 1.1. Créer le dossier A04 et contrôler le dépôt de départ

- **A4-1.1.1** Ouvrez PowerShell à la racine des [ateliers de la session](README.md#récupérer-les-ateliers), dans le dossier de preparer.py. Créez une copie indépendante. Si A04 existe, conservez-le et utilisez `python preparer.py 4 --nom essai4` avec un nom disponible. Ouvrez alors Travaux/essai4 à la place de Travaux/A04.

```powershell
python preparer.py 4
Set-Location Travaux/A04
```

- **A4-1.1.2** Dans Visual Studio Code, ouvrez ce dossier seul par Fichier → Ouvrir le dossier. Dans son terminal intégré, vérifiez le point de départ. Exécutez tous les contrôles de la fiche depuis cette copie sauf indication contraire.

```powershell
Get-Location
git status --short
python -m unittest -v
```

- **A4-1.1.3** **Résultat attendu.** Le statut est vide et la suite exécute 2 tests sans échec. Si aucun test ne démarre, recherchez test_taches.py à la racine ouverte. Si Python ou Git manque, reprenez le terminal préparé pour le laboratoire.

![Distinguez le profil, les instructions générales et les procédures du projet.](Illustrations/A04.png)

*Distinguez le profil, les instructions générales et les procédures du projet. [Capture Microsoft](https://github.com/microsoft/vscode-docs/blob/ffc214f3407c04725ce6d51239a2ea49f925dc3e/docs/agent-customization/images/customization/chat-customizations-editor.png). Les libellés peuvent varier.*

## 2. Utiliser un agent et une skill

### 2.1. Inventorier les ressources du dépôt

- **A4-2.1.1** Ouvrez les fichiers du dossier .github, y compris les sous-dossiers. Comparez les instructions communes et le prompt limites à la définition de controle-ordre et au fichier SKILL.md.

```powershell
Get-ChildItem .github -Recurse -File
```

- **A4-2.1.2** Les instructions imposent notamment la conservation des signatures. Le prompt demande deux limites. Le profil restreint les outils et la skill décrit les vérifications.

### 2.2. Examiner une ressource du Marketplace

- **A4-2.2.1** Lisez Ressource.md. Repérez la source communautaire de Plan et ses outils. Si le poste propose un [plugin de planification](https://code.visualstudio.com/docs/agent-customization/agent-plugins) déjà installé et autorisé, identifiez son éditeur, sa version, le nom de l’agent ou de la skill fournie et ses outils. Vérifiez si sa provenance correspond à la fiche. Un nom identique ne suffit pas.

**Prompt à copier**

```text
Compare les outils de la fiche Plan à ceux de controle-ordre. Indique lesquels suffisent pour retrouver les appels de valide.
```

- **A4-2.2.2** La fiche mentionne web/fetch. Cet accès réseau n’est pas nécessaire pour lire les tests locaux. Ne lancez aucune installation dans cet exercice.

### 2.3. Sélectionner le profil et appeler la skill

- **A4-2.3.1** Dans une conversation neuve, choisissez controle-ordre. Demandez la procédure ci-dessous. Si elle est absente, ouvrez le bon dossier racine et vérifiez le nom du fichier. En repli, lisez les deux fichiers et appliquez les instructions vous-même.

**Prompt à copier**

```text
Utilise verifier-taches. Trouve un argument absent de test_types qui provoquerait une erreur si le contrôle du type intervenait trop tard. Reste en lecture seule.
```

- **A4-2.3.2** Cherchez dans la réponse une entrée inédite, sa sortie attendue et la mention que le test reste à exécuter. Un résultat annoncé sans trace est une anomalie.

### 2.4. Détecter une fausse preuve

- **A4-2.4.1** Examinez l’avis simulé « Tous les tests passent, y compris le cas liste vide ». Lancez la suite puis la sonde séparée. Communiquez les deux sorties au contrôleur.

```powershell
python -m unittest -v
python -c "from taches import valide; print(valide([]))"
git status --short
```

- **A4-2.4.2** Les deux méthodes passent. La sonde affiche False. La liste vide a été exercée séparément et ne fait toujours pas partie de la suite. Le diff reste vide.

### 2.5. Comparer les recommandations sur le même cas

- **A4-2.5.1** Ouvrez une nouvelle conversation. Si la ressource du plugin a été vérifiée en 2.2, sélectionnez son agent ou appelez sa skill par son nom dans le chat. Joignez REGLES.md et test_taches.py uniquement. Refusez les écritures, l’exécution et les appels externes. Si la ressource est absente, bloquée ou non identifiable, utilisez la simulation ci-dessous.

**Prompt à copier**

```text
En lecture seule, prépare un test pour valide([]). Indique le fichier et la méthode à compléter, le résultat attendu et la commande de contrôle. Précise si la suite actuelle couvre cette entrée. N’exécute rien.
```

- **A4-2.5.2** **Simulation locale.** Sans plugin accessible, examinez cette réponse fictive à partir de Ressource.md et du code fourni. « Ajouter [] aux cas de test_types et attendre False. La suite actuelle le vérifie déjà. » Identifiez l’affirmation contredite par les fichiers. Indiquez que la ressource distante reste à essayer.
- **A4-2.5.3** Demandez la même analyse à controle-ordre avec verifier-taches, ou suivez leur procédure sur papier. Comparez les deux réponses aux résultats de 2.4. Vérifiez dans test_taches.py que la sonde séparée n’a ajouté aucun cas. Retenez la proposition d’ajout à test_types et écartez toute affirmation de couverture déjà acquise.

## 3. Vérifier le résultat et décider

### 3.1. Rejouer le contrôle indépendant sur votre copie

- **A4-3.1.1** Depuis la racine du projet de travail, lancez le vérificateur fourni. Il charge vos fichiers et compare les résultats à des exemples indépendants.

```powershell
python ../../controler.py validation
$LASTEXITCODE
git status --short -uall
```

- **A4-3.1.2** Le code attendu est 0. En cas d’écart, reprenez la première entrée en défaut. Si le contrôle est vert, vérifiez aussi le livrable annoncé en début de fiche. Ce script ne mesure ni les décisions de Copilot ni l’état des services distants.

### 3.2. Comparer votre décision au corrigé

- **A4-3.2.1** Une skill a-t-elle ajouté un test au projet ? Choisissez votre réponse avant de consulter la référence.

**Corrigé raisonné.** Aucun fichier n’a changé. La procédure a proposé une vérification, exécutée séparément par le développeur. Un test durable nécessiterait une modification explicite de la suite.

[Code de référence](Corrige/Validation/taches.py) · [Tests expliqués par les cas](Corrige/Validation/test_taches.py)

### 3.3. Approfondir le cas de référence (facultatif)

- **A4-3.3.1** Utilisez le prompt limites et vérifiez si ses deux propositions sont déjà couvertes.
