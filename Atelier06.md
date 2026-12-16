# Atelier 6 — Construire un ordonnanceur de tâches

Vous devez livrer un ordonnanceur qui respecte les prérequis, même quand une tâche bloquée est la plus urgente. Le demandeur modifiera le critère de départage.

**Livrable attendu.** Une fonction ordre avec tests, une règle actualisée et une démonstration de non-régression.

**Environnement.** Copie personnelle du dépôt cloné, Python 3.12 sans paquet externe, Git 2, PowerShell 7 et Visual Studio Code avec Copilot connecté au compte de laboratoire. Utilisez uniquement des données simulées et des dossiers locaux autorisés. Les références en gras identifient chaque tâche en cas de blocage. Vous effectuez les contrôles vous-même.

## 1. Préparer une copie indépendante

### 1.1. Créer le dossier A06 et contrôler le dépôt de départ

- **A6-1.1.1** Ouvrez PowerShell dans le dossier githubcopilotawareness cloné à l’[atelier 1](Atelier01.md), qui contient preparer.py, et récupérez la dernière version avec `git pull --ff-only`. Sans ce dossier, clonez d’abord le dépôt selon le [guide de récupération](README.md#récupérer-les-ateliers). Pour disposer d’un état initial reproductible, exécutez le bloc suivant. Le script crée un dépôt Git local avec une révision de référence. Si A06 existe déjà, conservez-le et utilisez `python preparer.py 6 --nom essai2` puis ouvrez Travaux/essai2.


```powershell
python preparer.py 6
Set-Location Travaux/A06
```

- **A6-1.1.2** Dans Visual Studio Code, ouvrez ce dossier seul par Fichier → Ouvrir le dossier. Dans son terminal intégré, vérifiez le point de départ. Exécutez tous les contrôles de la fiche depuis cette copie sauf indication contraire.


```powershell
Get-Location
git status --short
python -m unittest -v
```

- **A6-1.1.3** **Résultat attendu.** Le statut est vide et la suite exécute 2 tests sans échec. Si aucun test ne démarre, recherchez test_taches.py à la racine ouverte. Si Python ou Git manque, reprenez le terminal préparé pour le laboratoire.

![Identifiez la session du terminal et son dossier avant d’accorder un accès.](Illustrations/A06.png)

*Identifiez la session du terminal et son dossier avant d’accorder un accès. [Capture Microsoft](https://github.com/microsoft/vscode-docs/blob/ffc214f3407c04725ce6d51239a2ea49f925dc3e/docs/agents/images/copilot-cli/copilot-cli-in-terminal.png). Les libellés peuvent varier.*

## 2. Construire un ordonnanceur de tâches

### 2.1. Comparer les contextes de travail

- **A6-2.1.1** Dans le terminal, vérifiez le répertoire. Si disponibles, repérez dans Copilot CLI (Command Line Interface, assistant du terminal) et GitHub Copilot App la session, la branche et les permissions. Revenez dans Visual Studio Code pour le défi. Sans ces interfaces, comparez le chemin local au nom de branche dans revue.md.


```powershell
Get-Location
git branch --show-current
Get-Content REGLES.md
```

- **A6-2.1.2** Le dossier local contient REGLES.md. Une autre session ne possède pas nécessairement vos modifications locales. Conservez un seul éditeur actif pour ce défi.

### 2.2. Prédire les choix avant de coder

- **A6-2.2.1** Utilisez Plan avec le contrat fourni. Chaque tâche est un triplet composé du nom, de la priorité puis des prérequis. Comparez sa proposition à la trace de référence sous le corrigé.

**Prompt à copier**

```text
Prépare un algorithme pour [('A',1,[]),('B',3,['A']),('C',2,[])]. À chaque tour, indique les tâches libres et la décision. N’écris aucun fichier.
```

- **A6-2.2.2** A et C sont libres. C sort avant A. B ne devient disponible qu’après A. Un tri global placerait B trop tôt.

### 2.3. Créer le premier test discriminant

- **A6-2.3.1** Demandez à Agent une méthode test_priorite dans Tests qui attend les noms C, A, B dans cet ordre. Faites lancer le test seul avant toute implémentation.

**Prompt à copier**

```text
Ajoute uniquement test_priorite à test_taches.py avec les trois tâches du plan. Compare la liste des noms à ['C','A','B'].
```
**Contrôle dans le terminal**

```powershell
python -m unittest -v test_taches.Tests.test_priorite
```

- **A6-2.3.2** NotImplementedError est attendu sur le projet initial. Si une assertion sans appel à ordre passe, faites réécrire le test.

### 2.4. Implémenter le minimum et détecter les blocages

- **A6-2.4.1** Autorisez maintenant la modification de ordre et l’ajout de tests de cycle, liste vide et égalité. Ne lancez le programme qu’après avoir vérifié que chaque tour retire une tâche ou lève une exception.

**Prompt à copier**

```text
Implémente ordre sans modifier la liste reçue. Recalcule les tâches libres après chaque choix. Garde la première à priorité égale. Lève ValueError si toutes les tâches restantes sont bloquées. Couvre le vide et le cycle.
```
**Contrôle dans le terminal**

```powershell
python ../../controler.py stable
```

- **A6-2.4.2** Le contrôle stable doit accepter C avant A à priorité égale. Si B sort trop tôt, filtrez les prérequis avant de comparer les priorités.

### 2.5. Traiter une modification de règle

- **A6-2.5.1** Avec controle-ordre et verifier-taches, demandez un exemple qui distingue stabilité et nom croissant. Dans REGLES.md et test_egalite, exigez désormais A puis C pour C puis A de priorité 2. Lancez le test sans toucher au code.

**Prompt à copier**

```text
Propose deux tâches libres de même priorité en ordre alphabétique inverse. Donne les résultats avant et après le changement. Ne modifie aucun fichier.
```
**Contrôle dans le terminal**

```powershell
python -m unittest -v test_taches.Tests.test_egalite
```

- **A6-2.5.2** Une différence entre C,A et A,C est attendue. Si le test passe déjà, vérifiez que l’entrée est réellement dans l’ordre C puis A.

### 2.6. Réaliser la seconde version avec Agent

- **A6-2.6.1** Faites changer uniquement la clé de choix et l’exemple de README.md. Comparez la version obtenue au dossier Corrige/V2. Exécutez les tests et relisez le diff.

**Prompt à copier**

```text
À égalité, choisis le nom croissant. Garde la plus grande priorité numérique et le respect des prérequis. Actualise l’exemple du guide.
```
**Contrôle dans le terminal**

```powershell
python -m unittest -v
git diff --stat
```

- **A6-2.6.2** A,C remplace C,A pour l’égalité. C,A,B demeure inchangé. Si le minimum manque encore, isolez le premier cas en échec et poursuivez depuis le corrigé V1 dans une copie séparée. Pour cela, lancez depuis votre terminal actuel les commandes ci-dessous, ouvrez le dossier reprise et réappliquez la nouvelle règle de départage.

```powershell
python ../../preparer.py 6 --nom reprise
Copy-Item ../../Corrige/V1/* ../reprise/
```

## 3. Vérifier le résultat et décider

### 3.1. Rejouer le contrôle indépendant sur votre copie

- **A6-3.1.1** Depuis la racine du projet de travail, lancez le vérificateur fourni. Il charge vos fichiers et compare les résultats à des exemples indépendants. Si un calcul tourne sans fin, interrompez-le avec Ctrl+C et contrôlez la progression de la boucle.


```powershell
python ../../controler.py nom
$LASTEXITCODE
git status --short -uall
```

- **A6-3.1.2** Le code attendu est 0. En cas d’écart, reprenez la première entrée en défaut. Si le contrôle est vert, vérifiez aussi le livrable annoncé en début de fiche. Ce script ne mesure ni les décisions de Copilot ni l’état des services distants.

### 3.2. Comparer votre décision au corrigé

- **A6-3.2.1** Pourquoi recalculer les tâches libres après chaque choix ? Choisissez votre réponse avant de consulter la référence.

**Corrigé raisonné.** Après A, une tâche B plus urgente peut devenir disponible et passer devant une tâche C déjà libre. La version 2 utilise min(libres, key=lambda t: (-t[1], t[0])).

[Code de référence](Corrige/V2/taches.py) · [Tests expliqués par les cas](Corrige/V2/test_taches.py)

| État | Tâches libres | Décision |
|---|---|---|
| A(1), B(3) après A, C(2) | A, C | C est la plus prioritaire |
| C terminée | A | B attend encore A |
| C et A terminées | B | Terminer par B |

[Première version stable](Corrige/V1/taches.py) · [Seconde version par nom](Corrige/V2/taches.py)


### 3.3. Approfondir le cas de référence (facultatif)

- **A6-3.3.1** Ajoutez un test avec B dépendant de A et C. Tant qu’un seul des deux prérequis est terminé, B doit rester exclue.
