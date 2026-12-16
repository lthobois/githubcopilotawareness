# Atelier 5 — Décider après une revue assistée

Une revue suggère deux modifications contradictoires. Vous devez reproduire le défaut réel et juger la dernière révision d’une tâche déléguée.

**Livrable attendu.** Une correction locale prouvée et une décision d’intégration justifiée par la révision testée.

**Environnement.** Dossier personnel des ateliers, Python 3.12 sans paquet externe, Git 2, PowerShell 7 et Visual Studio Code avec Copilot connecté au compte de laboratoire. Utilisez uniquement des données simulées et des dossiers locaux autorisés. Les références en gras identifient chaque tâche en cas de blocage. Vous effectuez les contrôles vous-même.

## 1. Préparer une copie indépendante

### 1.1. Créer le dossier A05 et contrôler le dépôt de départ

- **A5-1.1.1** Ouvrez PowerShell à la racine des [ateliers de la session](README.md#récupérer-les-ateliers), dans le dossier de preparer.py. Créez une copie indépendante. Si A05 existe, conservez-le et utilisez `python preparer.py 5 --nom essai5` avec un nom disponible. Ouvrez alors Travaux/essai5 à la place de Travaux/A05.

```powershell
python preparer.py 5
Set-Location Travaux/A05
```

- **A5-1.1.2** Dans Visual Studio Code, ouvrez ce dossier seul par Fichier → Ouvrir le dossier. Dans son terminal intégré, vérifiez le point de départ. Exécutez tous les contrôles de la fiche depuis cette copie sauf indication contraire.

```powershell
Get-Location
git status --short
python -m unittest -v
```

- **A5-1.1.3** **Résultat attendu.** Le statut est vide et la suite exécute 2 tests sans échec. Si aucun test ne démarre, recherchez test_taches.py à la racine ouverte. Si Python ou Git manque, reprenez le terminal préparé pour le laboratoire.

![Repérez la ligne visée par une observation de revue.](Illustrations/A05.png)

*Repérez la ligne visée par une observation de revue. [Capture Microsoft](https://github.com/microsoft/vscode-docs/blob/ffc214f3407c04725ce6d51239a2ea49f925dc3e/docs/sourcecontrol/images/overview/copilot-code-review-results.png). Les libellés peuvent varier.*

## 2. Décider après une revue assistée

### 2.1. Introduire une régression contrôlée

- **A5-2.1.1** Dans valide, remplacez uniquement <= 3 par < 3. Enregistrez et inspectez le diff avant de lancer le test des bornes.

```powershell
git diff -- taches.py
python -m unittest -v test_taches.Tests.test_bornes
```

- **A5-2.1.2** L’échec sur 3 prouve que le changement altère une entrée valide. Si rien n’échoue, vérifiez le fichier chargé et la présence du test_bornes.

### 2.2. Obtenir une revue et trier deux avis

- **A5-2.2.1** Dans le contrôle de code source, lancez la revue Copilot des modifications si elle est disponible. Pour la revue dans le chat, copiez le diff ci-dessous avant de corriger la borne, puis ajoutez la demande suivante. Si la revue intégrée est absente, utilisez directement cette méthode.

```powershell
git --no-pager diff -- taches.py test_taches.py
```

**Prompt à copier**

```text
Analyse uniquement le diff fourni. Pour chaque anomalie, cite le fichier, la ligne modifiée et une entrée qui reproduit le défaut. Ne modifie rien et n’exécute aucune commande.
```

- **A5-2.2.2** Comparez les avis obtenus aux deux remarques simulées « rétablir la borne inclusive » et « simplifier le contrôle avec isinstance ». Joignez REGLES.md à la conversation, puis envoyez cette relance.

**Prompt à copier**

```text
Deux avis sont proposés : « rétablir la borne inclusive » et « simplifier le contrôle avec isinstance ». Pour chaque avis, donne une entrée et le résultat attendu par REGLES.md. Distingue la correction du défaut observé et la suggestion qui change le comportement pour True. Ne modifie rien.
```

- **A5-2.2.3** La première remarque dispose d’un cas reproductible. Évaluez la seconde séparément. Ne remplacez pas automatiquement le code par la suggestion.

### 2.3. Écarter le conseil qui réintroduit True

- **A5-2.3.1** Comparez les deux expressions de type dans le terminal. Rétablissez <= 3 sans changer le reste puis relancez la suite.

```powershell
python -c "print(isinstance(True,int), type(True) is int)"
python -m unittest -v
git status --short
```

- **A5-2.3.2** True puis False démontrent la différence. Les deux tests repassent. Le statut doit retrouver son état initial.

### 2.4. Suivre une tâche distante dans les sessions

- **A5-2.4.1** Si le dépôt pédagogique distant est autorisé, ouvrez la session préparée dans Visual Studio Code. Retrouvez le dépôt, la branche, la proposition de fusion et la dernière révision contrôlée. Vérifiez droits, réseau, environnement et budget avant toute délégation. Dans tous les cas, comparez la trace locale.

```powershell
Get-Content revue.md
```

- **A5-2.4.2** Dans revue.md, seule la révision 12 est couverte. La 13 modifie le code. L’avis favorable de la 12 ne suffit plus. Laissez la fusion en attente.

## 3. Vérifier le résultat et décider

### 3.1. Rejouer le contrôle indépendant sur votre copie

- **A5-3.1.1** Depuis la racine du projet de travail, lancez le vérificateur fourni. Il charge vos fichiers et compare les résultats à des exemples indépendants.

```powershell
python ../../controler.py validation
$LASTEXITCODE
git status --short -uall
```

- **A5-3.1.2** Le code attendu est 0. En cas d’écart, reprenez la première entrée en défaut. Si le contrôle est vert, vérifiez aussi le livrable annoncé en début de fiche. Ce script ne mesure ni les décisions de Copilot ni l’état des services distants.

### 3.2. Comparer votre décision au corrigé

- **A5-3.2.1** Que prouve votre suite locale sur la révision distante 13 ? Choisissez votre réponse avant de consulter la référence.

**Corrigé raisonné.** Rien tant que l’identité des versions n’est pas établie. La correction locale est vérifiée. Il reste à obtenir les contrôles de la révision 13 avant intégration.

[Code de référence](Corrige/Validation/taches.py) · [Tests expliqués par les cas](Corrige/Validation/test_taches.py)

### 3.3. Approfondir le cas de référence (facultatif)

- **A5-3.3.1** Remplacez provisoirement 1 <= p par 1 < p. Le test doit maintenant échouer sur 1. Restaurez la borne.
