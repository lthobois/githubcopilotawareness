# Atelier 6 — Construire un ordonnanceur de tâches

Vous devez livrer un ordonnanceur qui respecte les prérequis, même quand une tâche bloquée est la plus urgente. Le demandeur modifiera le critère de départage.

**Livrable attendu.** Une fonction ordre avec tests, une règle actualisée et une démonstration de non-régression.

**Environnement.** Dossier personnel des ateliers, Python 3.12 sans paquet externe, Git 2, PowerShell 7 et Visual Studio Code avec Copilot connecté au compte de laboratoire. Utilisez uniquement des données simulées et des dossiers locaux autorisés. Les références en gras identifient chaque tâche en cas de blocage. Vous effectuez les contrôles vous-même.

## 1. Préparer une copie indépendante

### 1.1. Créer le dossier A06 et contrôler le dépôt de départ

- **A6-1.1.1** Ouvrez PowerShell à la racine des [ateliers de la session](README.md#récupérer-les-ateliers), dans le dossier de preparer.py. Créez une copie indépendante. Si A06 existe, conservez-le et utilisez `python preparer.py 6 --nom essai6` avec un nom disponible. Ouvrez alors Travaux/essai6 à la place de Travaux/A06.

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
Ajoute uniquement test_priorite à test_taches.py avec ordre([('A',1,[]),('B',3,['A']),('C',2,[])]). Compare la liste des noms à ['C','A','B'].
```
**Contrôle dans le terminal**

```powershell
python -m unittest -v test_taches.Tests.test_priorite
```

- **A6-2.3.2** NotImplementedError est attendu sur le projet initial. Si une assertion sans appel à ordre passe, faites réécrire le test.

### 2.4. Implémenter le minimum et détecter les blocages

- **A6-2.4.1** Autorisez la modification de ordre, l’ajout de cinq tests et la rédaction du premier exemple de README.md. Ne lancez le programme qu’après avoir vérifié que chaque tour retire une tâche ou lève une exception.

**Prompt à copier**

```text
Implémente ordre dans taches.py sans modifier la liste reçue ni les listes de prérequis. À chaque tour, prends la plus grande priorité parmi les tâches libres. À égalité, garde la première dans l’ordre d’entrée. Lève ValueError si toutes les tâches restantes sont bloquées.
Dans Tests, conserve les trois méthodes existantes et ajoute exactement ces méthodes dans test_taches.py :
- test_chaine : B dépend de A, résultat A puis B.
- test_blocage : vérifie séparément ValueError pour un cycle A-B-A et pour un prérequis inconnu Z.
- test_vide : une liste vide donne une liste vide.
- test_egalite : pour [('C',2,[]),('A',2,[])], attends ['C','A'].
- test_entree_intacte : conserve une copie profonde avec deepcopy de [('B',3,['A']),('A',1,[]),('C',2,[])]. Après l’appel, compare le lot initial à cette copie.
Documente l’exemple de test_egalite dans README.md. Attends ma relecture avant toute exécution.
```

**Contrôle dans le terminal**

```powershell
python -m unittest -v
python ../../controler.py stable
```

- **A6-2.4.2** Vérifiez les huit méthodes, dont test_egalite et test_entree_intacte. Le contrôle stable doit accepter C avant A à priorité égale. Si B sort trop tôt, filtrez les prérequis avant de comparer les priorités. Si une entrée change, recherchez une suppression dans la liste d’origine ou dans les prérequis.
- **A6-2.4.3** **Reprise facultative.** Si la première version reste incomplète, identifiez le premier échec puis créez une copie séparée depuis A06. Si reprise existe déjà, choisissez un autre nom aux deux lignes. N’utilisez le corrigé que dans le nouveau dossier.

```powershell
python ../../preparer.py 6 --nom reprise
if ($LASTEXITCODE -eq 0) { Copy-Item ../../Corrige/V1/* ../reprise/ }
```

- **A6-2.4.4** Si vous avez choisi la reprise, ouvrez le nouveau dossier seul, relancez les deux contrôles de 2.4 et poursuivez depuis cette copie.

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

- **A6-2.5.2** Attendez un échec d’assertion entre C,A et A,C. Une méthode introuvable signale un test manquant. Revenez alors à 2.4. Si le test passe déjà, vérifiez que l’entrée est réellement dans l’ordre C puis A.

### 2.6. Réaliser la seconde version avec Agent

- **A6-2.6.1** Revenez à l’agent de développement. Faites changer uniquement la clé de choix et l’exemple de README.md. Comparez la version obtenue au dossier Corrige/V2. Exécutez les tests et relisez le diff.

**Prompt à copier**

```text
À égalité, choisis le nom croissant. Garde la plus grande priorité numérique et le respect des prérequis. Actualise l’exemple du guide.
```
**Contrôle dans le terminal**

```powershell
python -m unittest -v
git diff --stat
```

- **A6-2.6.2** Les huit tests réussissent. A,C remplace C,A pour l’égalité. C,A,B demeure inchangé. Vérifiez que REGLES.md et README.md racontent le même exemple et que les changements se limitent à ces deux fichiers et aux deux fichiers Python.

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
