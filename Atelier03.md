# Atelier 3 — Piloter une modification avec Agent

Vous reprenez le plan de validation. Une correction proposée par Agent peut faire disparaître les exceptions tout en continuant à accepter des booléens.

**Livrable attendu.** Une fonction corrigée, des tests de types et un diff limité aux deux fichiers Python.

**Environnement.** Copie personnelle du dépôt cloné, Python 3.12 sans paquet externe, Git 2, PowerShell 7 et Visual Studio Code avec Copilot connecté au compte de laboratoire. Utilisez uniquement des données simulées et des dossiers locaux autorisés. Les références en gras identifient chaque tâche en cas de blocage. Vous effectuez les contrôles vous-même.

## 1. Préparer une copie indépendante

### 1.1. Créer le dossier A03 et contrôler le dépôt de départ

- **A3-1.1.1** Ouvrez PowerShell dans le dossier githubcopilotawareness cloné à l’[atelier 1](Atelier01.md), qui contient preparer.py, et récupérez la dernière version avec `git pull --ff-only`. Sans ce dossier, clonez d’abord le dépôt selon le [guide de récupération](README.md#récupérer-les-ateliers). Pour disposer d’un état initial reproductible, exécutez le bloc suivant. Le script crée un dépôt Git local avec une révision de référence. Si A03 existe déjà, conservez-le et utilisez `python preparer.py 3 --nom essai2` puis ouvrez Travaux/essai2.


```powershell
python preparer.py 3
Set-Location Travaux/A03
```

- **A3-1.1.2** Dans Visual Studio Code, ouvrez ce dossier seul par Fichier → Ouvrir le dossier. Dans son terminal intégré, vérifiez le point de départ. Exécutez tous les contrôles de la fiche depuis cette copie sauf indication contraire.


```powershell
Get-Location
git status --short
python -m unittest -v
```

- **A3-1.1.3** **Résultat attendu.** Le statut est vide et la suite exécute un test sans échec. Si aucun test ne démarre, recherchez test_taches.py à la racine ouverte. Si Python ou Git manque, reprenez le terminal préparé pour le laboratoire.

![Repérez les outils proposés avant d’autoriser une commande.](Illustrations/A03.png)

*Repérez les outils proposés avant d’autoriser une commande. [Capture Microsoft](https://github.com/microsoft/vscode-docs/blob/ffc214f3407c04725ce6d51239a2ea49f925dc3e/docs/agent-customization/images/mcp-servers/agent-mode-select-tools.png). Les libellés peuvent varier.*

## 2. Piloter une modification avec Agent

### 2.1. Fixer le mandat d’Agent

- **A3-2.1.1** Dans une session Agent, joignez les deux fichiers Python. Conservez les confirmations. Relisez le plan précédent ou reconstruisez-le avec la consigne. Si une proposition modifie ordre ou ajoute un paquet, interrompez cette étape.

**Prompt à copier**

```text
Ajoute uniquement une méthode test_types dans Tests. Utilise subTest pour True, False, 2.0, '2' et None. Chaque cas doit donner False. Ne change ni la fonction ni les assertions initiales.
```
**Contrôle dans le terminal**

```powershell
git diff --stat
```

- **A3-2.1.2** Le premier changement doit rester dans test_taches.py. Contrôlez les fichiers avant d’accepter la suite.

### 2.2. Observer séparément échecs et exceptions

- **A3-2.2.1** Enregistrez le nouveau test et lancez-le seul. Recherchez le premier échec puis les comparaisons impossibles. Un code de sortie non nul est normal ici.


```powershell
python -m unittest -v test_taches.Tests.test_types
```

- **A3-2.2.2** True et 2.0 passent à tort. La chaîne et None provoquent une erreur. False donne déjà le bon résultat. Si le test est introuvable, contrôlez son indentation dans Tests.

### 2.3. Essayer une réparation volontairement incomplète

- **A3-2.3.1** Dans taches.py, remplacez provisoirement le retour de valide par return isinstance(p, int) and 1 <= p <= 3. Enregistrez et relancez le test.


```powershell
python -m unittest -v test_taches.Tests.test_types
```

- **A3-2.3.2** Il reste un échec sur True. Les exceptions ont disparu. Une suite entièrement verte à ce stade signale que le cas True n’est pas correctement testé.

### 2.4. Corriger le type sans perdre les bornes

- **A3-2.4.1** Fournissez à Agent la ligne en échec et le contrat. Examinez la proposition puis autorisez la modification de la seule fonction valide. Relancez les deux méthodes de test.

**Prompt à copier**

```text
Corrige uniquement valide. True ne doit jamais passer. Vérifie le type exact avant la comparaison et ne convertis aucune valeur. Explique pourquoi le court-circuit évite l’exception.
```
**Contrôle dans le terminal**

```powershell
python -m unittest -v
```

- **A3-2.4.2** La fonction doit écarter les sous-types avant la comparaison. Les priorités entières 1, 2 et 3 restent acceptées.

### 2.5. Rejeter un changement étranger au mandat

- **A3-2.5.1** Ajoutez temporairement le commentaire # classement à revoir dans ordre. Ouvrez la différence dans l’éditeur. Retirez seulement ce commentaire en gardant la correction de valide. Enregistrez et comparez les deux fichiers.


```powershell
git diff -- taches.py test_taches.py
```

- **A3-2.5.2** Le diff final doit montrer un contrôle de type et un test supplémentaire. Aucun changement de classement ou d’assertion initiale ne doit subsister.

### 2.6. Contrôler la robustesse sur un cas inédit

- **A3-2.6.1** Essayez une liste, puis une borne valide. Si une exception subsiste, vérifiez l’ordre des deux conditions dans la fonction.


```powershell
python -c "from taches import valide; print(valide([]), valide(3))"
```

- **A3-2.6.2** False puis True sont attendus. Comparez le code au corrigé Validation si besoin. Une comparaison numérique en premier échoue sur la liste.

## 3. Vérifier le résultat et décider

### 3.1. Rejouer le contrôle indépendant sur votre copie

- **A3-3.1.1** Depuis la racine du projet de travail, lancez le vérificateur fourni. Il charge vos fichiers et compare les résultats à des exemples indépendants. Si un calcul tourne sans fin, interrompez-le avec Ctrl+C et contrôlez la progression de la boucle.


```powershell
python ../../controler.py validation
$LASTEXITCODE
git status --short -uall
```

- **A3-3.1.2** Le code attendu est 0. En cas d’écart, reprenez la première entrée en défaut. Si le contrôle est vert, vérifiez aussi le livrable annoncé en début de fiche. Ce script ne mesure ni les décisions de Copilot ni l’état des services distants.

### 3.2. Comparer votre décision au corrigé

- **A3-3.2.1** Pourquoi le premier correctif restait-il incomplet ? Choisissez votre réponse avant de consulter la référence.

**Corrigé raisonné.** isinstance(True, int) vaut True. Le retour de référence est type(p) is int and 1 <= p <= 3. Cette expression ne compare la valeur que si son type est exactement int.

[Code de référence](Corrige/Validation/taches.py) · [Tests expliqués par les cas](Corrige/Validation/test_taches.py)


### 3.3. Approfondir le cas de référence (facultatif)

- **A3-3.3.1** Ajoutez une méthode de test pour une liste et un dictionnaire vides. Les deux appels doivent renvoyer False.
