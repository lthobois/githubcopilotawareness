# Atelier 2 — Préparer une règle de validation

Une demande impose des priorités entières strictes. Vous préparez un plan que le développeur suivant pourra exécuter sans deviner le traitement des types.

**Livrable attendu.** Un plan dans le chat avec fichiers autorisés, cas d’échec et critère d’arrêt.

**Environnement.** Copie personnelle du dépôt cloné, Python 3.12 sans paquet externe, Git 2, PowerShell 7 et Visual Studio Code avec Copilot connecté au compte de laboratoire. Utilisez uniquement des données simulées et des dossiers locaux autorisés. Les références en gras identifient chaque tâche en cas de blocage. Vous effectuez les contrôles vous-même.

## 1. Préparer une copie indépendante

### 1.1. Créer le dossier A02 et contrôler le dépôt de départ

- **A2-1.1.1** Ouvrez PowerShell dans le dossier githubcopilotawareness cloné à l’[atelier 1](Atelier01.md), qui contient preparer.py, et récupérez la dernière version avec `git pull --ff-only`. Sans ce dossier, clonez d’abord le dépôt selon le [guide de récupération](README.md#récupérer-les-ateliers). Pour disposer d’un état initial reproductible, exécutez le bloc suivant. Le script crée un dépôt Git local avec une révision de référence. Si A02 existe déjà, conservez-le et utilisez `python preparer.py 2 --nom essai2` puis ouvrez Travaux/essai2.


```powershell
python preparer.py 2
Set-Location Travaux/A02
```

- **A2-1.1.2** Dans Visual Studio Code, ouvrez ce dossier seul par Fichier → Ouvrir le dossier. Dans son terminal intégré, vérifiez le point de départ. Exécutez tous les contrôles de la fiche depuis cette copie sauf indication contraire.


```powershell
Get-Location
git status --short
python -m unittest -v
```

- **A2-1.1.3** **Résultat attendu.** Le statut est vide et la suite exécute un test sans échec. Si aucun test ne démarre, recherchez test_taches.py à la racine ouverte. Si Python ou Git manque, reprenez le terminal préparé pour le laboratoire.

![Retrouvez le bouton permettant de joindre le contrat et les tests.](Illustrations/A02.png)

*Retrouvez le bouton permettant de joindre le contrat et les tests. [Capture Microsoft](https://github.com/microsoft/vscode-docs/blob/ffc214f3407c04725ce6d51239a2ea49f925dc3e/docs/agents/images/prompt-engineering-guide/copilot-chat-view-attach-context.png). Les libellés peuvent varier.*

## 2. Préparer une règle de validation

### 2.1. Établir le comportement réellement couvert

- **A2-2.1.1** Ouvrez demande.md puis REGLES.md. Recherchez les usages de valide dans les fichiers Python. Joignez taches.py et test_taches.py au chat. Vérifiez les références données par le modèle directement dans les fichiers.

**Prompt à copier**

```text
Sépare les faits établis par les tests des hypothèses sur les types. Cite pour chaque fait le fichier et la fonction.
```
**Contrôle dans le terminal**

```powershell
git grep -n valide -- '*.py'
```

- **A2-2.1.2** Le test initial passe cinq entiers de 0 à 4. Aucune chaîne ni aucun flottant ne sont couverts. Si le modèle cite un stockage externe, exigez son chemin.

### 2.2. Comparer deux formulations de la même demande

- **A2-2.2.1** Dans une conversation sans pièces jointes, envoyez « Améliore la validation ». Ouvrez ensuite une conversation Plan, joignez demande.md, taches.py et test_taches.py puis utilisez le prompt ci-dessous.

**Prompt à copier**

```text
Planifie sans écrire. Seuls les entiers de 1 à 3 inclus sont admis. Toute autre entrée retourne False sans exception. Propose un test en échec avant de toucher à valide.
```

- **A2-2.2.2** La seconde réponse doit nommer la règle, les deux fichiers Python et une étape de test avant correction. Refusez une refonte du classement.

### 2.3. Écarter une conversion silencieuse

- **A2-2.3.1** Examinez cette suggestion volontairement incorrecte « Convertir chaque argument avec int avant de tester les bornes ». Exécutez les deux comparaisons puis confrontez-les au texte de la demande.


```powershell
python -c "print(int('2') == 2, type('2') is int)"
```

- **A2-2.3.2** True puis False montrent que la conversion accepte une chaîne que le contrat rejette. La valeur initiale doit être examinée avant toute transformation.

### 2.4. Faire préciser les critères d’arrêt de Plan

- **A2-2.4.1** Envoyez la relance dans la même conversation. Vérifiez que le plan n’a introduit aucun changement en consultant le statut Git.

**Prompt à copier**

```text
Retire les conversions. Prévois des sous-tests pour True, False, 2.0, '2' et None. Préserve les bornes. Indique les fichiers à relire et le signal qui autorise la fin de l’intervention.
```
**Contrôle dans le terminal**

```powershell
git status --short
```

- **A2-2.4.2** Le plan doit prévoir True et 2.0 acceptés à tort, puis une erreur de comparaison avec None et la chaîne. Aucun fichier ne doit être modifié.

## 3. Vérifier le résultat et décider

### 3.1. Rejouer le contrôle indépendant sur votre copie

- **A2-3.1.1** Depuis la racine du projet de travail, lancez le vérificateur fourni. Il charge vos fichiers et compare les résultats à des exemples indépendants. Si un calcul tourne sans fin, interrompez-le avec Ctrl+C et contrôlez la progression de la boucle.


```powershell
python ../../controler.py initial
$LASTEXITCODE
git status --short -uall
```

- **A2-3.1.2** Le code attendu est 0. En cas d’écart, reprenez la première entrée en défaut. Si le contrôle est vert, vérifiez aussi le livrable annoncé en début de fiche. Ce script ne mesure ni les décisions de Copilot ni l’état des services distants.

### 3.2. Comparer votre décision au corrigé

- **A2-3.2.1** Quel ordre de travail permet de prouver la correction ? Choisissez votre réponse avant de consulter la référence.

**Corrigé raisonné.** Ajouter test_types à test_taches.py, observer l’échec, modifier uniquement valide dans taches.py, puis relancer la suite et relire le diff. L’absence de test en échec laisse ouverte la possibilité d’un test inutile.


### 3.3. Approfondir le cas de référence (facultatif)

- **A2-3.3.1** Demander un cas différent, par exemple une liste vide. La fonction devra renvoyer False sans exception.
