# Atelier 2 — Préparer une règle de validation

Une demande impose des priorités entières strictes. Vous préparez un plan que le développeur suivant pourra exécuter sans deviner le traitement des types.

**Livrable attendu.** Un plan enregistré dans Travaux/plan.txt avec fichiers autorisés, cas d’échec et critère d’arrêt.

**Environnement.** Dossier personnel des ateliers, Python 3.12 sans paquet externe, Git 2, PowerShell 7 et Visual Studio Code avec Copilot connecté au compte de laboratoire. Utilisez uniquement des données simulées et des dossiers locaux autorisés. Les références en gras identifient chaque tâche en cas de blocage. Vous effectuez les contrôles vous-même.

## 1. Préparer une copie indépendante

### 1.1. Créer le dossier A02 et contrôler le dépôt de départ

- **A2-1.1.1** Ouvrez PowerShell à la racine des [ateliers de la session](README.md#récupérer-les-ateliers), dans le dossier de preparer.py. Créez une copie indépendante. Si A02 existe, conservez-le et utilisez `python preparer.py 2 --nom essai2` avec un nom disponible. Ouvrez alors Travaux/essai2 à la place de Travaux/A02.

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

- **A2-2.2.1** Dans une conversation sans pièces jointes, envoyez « Améliore la validation ». Refusez toute modification. Dans une nouvelle conversation, choisissez Plan ou utilisez `/plan` si disponible. Sinon, restez en lecture seule. Joignez demande.md, taches.py et test_taches.py puis utilisez le prompt ci-dessous.

**Prompt à copier**

```text
Planifie sans écrire. Seuls les objets de type int exact de 1 à 3 inclus sont admis. Toute autre entrée, y compris un booléen, doit donner False sans exception. Limite le plan à test_taches.py et taches.py. Propose un test en échec avant de toucher à valide.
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

### 2.5. Transmettre le plan à une nouvelle session

- **A2-2.5.1** Depuis A02, ouvrez le fichier texte ci-dessous. S’il existe, conservez une copie de votre plan précédent avant de le remplacer. Complétez le modèle avec vos décisions puis enregistrez-le en UTF-8. Il se trouve dans Travaux, en dehors du dépôt A02.

```powershell
notepad ../plan.txt
```

```text
Règle retenue et types refusés :
Fichiers autorisés et éléments à préserver :
Premier test à ajouter dans Tests et entrées à examiner :
Commande pour lancer ce test avant correction :
Échecs et exceptions attendus avant correction :
Commandes de vérification après correction :
Critères d’arrêt :
```

- **A2-2.5.2** Relisez le fichier comme si vous découvriez le projet. Un autre développeur doit pouvoir créer test_types, reproduire le défaut, corriger valide et contrôler le résultat sans accéder au chat. Comparez au [plan de référence](Exemples/plan-reference.txt) et complétez les informations manquantes.

```powershell
Get-Content ../plan.txt
git status --short -uall
```

- **A2-2.5.3** Le statut de A02 reste vide. Préparez A03 seulement après l’enregistrement du plan.

## 3. Vérifier le résultat et décider

### 3.1. Rejouer le contrôle indépendant sur votre copie

- **A2-3.1.1** Depuis la racine du projet de travail, lancez le vérificateur fourni. Il charge vos fichiers et compare les résultats à des exemples indépendants.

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

- **A2-3.3.1** Demandez un cas différent, par exemple une liste vide. La fonction devra renvoyer False sans exception.
