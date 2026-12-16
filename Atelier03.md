# Atelier 3 — Piloter une modification avec Agent

Vous reprenez le plan de validation. Une correction proposée par Agent peut faire disparaître les exceptions tout en continuant à accepter des booléens.

**Livrable attendu.** Une fonction corrigée, des tests de types et un diff limité aux deux fichiers Python.

**Environnement.** Dossier personnel des ateliers, Python 3.12 sans paquet externe, Git 2, PowerShell 7 et Visual Studio Code avec Copilot connecté au compte de laboratoire. Utilisez uniquement des données simulées et des dossiers locaux autorisés. Les références en gras identifient chaque tâche en cas de blocage. Vous effectuez les contrôles vous-même.

## 1. Préparer une copie indépendante

### 1.1. Créer le dossier A03 et contrôler le dépôt de départ

- **A3-1.1.1** Ouvrez PowerShell à la racine des [ateliers de la session](README.md#récupérer-les-ateliers), dans le dossier de preparer.py. Créez une copie indépendante. Si A03 existe, conservez-le et utilisez `python preparer.py 3 --nom essai3` avec un nom disponible. Ouvrez alors Travaux/essai3 à la place de Travaux/A03.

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

- **A3-2.1.1** Repérez la source du plan annoncée par preparer.py. Il copie Travaux/plan.txt ou, à défaut, le plan de référence. Lisez plan.txt et demande.md dans A03. La demande précise la règle encore ambiguë dans REGLES.md. Corrigez toute divergence dans votre consigne avant de poursuivre. Dans une nouvelle session Agent, joignez explicitement ces deux documents et les deux fichiers Python. Gardez les confirmations actives. Si une proposition modifie ordre ou ajoute un paquet, interrompez cette étape.

**Prompt à copier**

```text
Lis plan.txt et demande.md. N’installe rien, ne contacte aucun service et ne lance aucune commande. Dans test_taches.py, ajoute uniquement une méthode test_types dans Tests. Utilise subTest pour True, False, 2.0, '2' et None. Chaque cas doit donner False. Ne change ni la fonction ni les assertions initiales.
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

- **A3-2.3.1** Dans taches.py, remplacez provisoirement le retour de valide par la ligne ci-dessous, en gardant son indentation. Enregistrez et relancez le test.

```python
    return isinstance(p, int) and 1 <= p <= 3
```

```powershell
python -m unittest -v test_taches.Tests.test_types
```

- **A3-2.3.2** Il reste un échec sur True. Les exceptions ont disparu. Une suite entièrement verte à ce stade signale que le cas True n’est pas correctement testé.

### 2.4. Corriger le type sans perdre les bornes

- **A3-2.4.1** Fournissez à Agent la ligne en échec et le contrat. Examinez la proposition puis autorisez la modification de la seule fonction valide. Vérifiez la commande proposée avant de l’approuver. Si l’agent ne la lance pas, exécutez-la dans le terminal.

**Prompt à copier**

```text
Corrige uniquement valide. True ne doit jamais passer. Vérifie le type exact avant la comparaison et ne convertis aucune valeur. Explique pourquoi le court-circuit évite l’exception. Demande mon accord avant de lancer python -m unittest -v. Aucune autre commande ni modification.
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

### 2.7. Obtenir une commande de recherche et la relire avant de l’exécuter

- **A3-2.7.1** Cliquez dans le terminal intégré et ouvrez le chat du terminal avec Ctrl+I. Si cette fonction est absente, utilisez le chat.

**Prompt à copier**

```text
Donne une commande PowerShell en lecture seule qui affiche, avec leur numéro, les lignes des fichiers Python de ce dossier contenant le mot valide.
```

- **A3-2.7.2** Lisez la commande avant de l’exécuter. Refusez-la si elle écrit, supprime, installe ou accède au réseau.
- **A3-2.7.3** Comparez son résultat à la recherche de référence, qui trouve la définition dans taches.py ainsi que l’import et les appels dans test_taches.py.

```powershell
git grep -n valide -- '*.py'
```

### 2.8. Vérifier qu’un test ciblé peut masquer une régression

- **A3-2.8.1** Dans valide, remplacez provisoirement la borne basse inclusive par une borne exclusive (`1 < p`). Enregistrez. Comparez le test ciblé à la suite entière.

```powershell
python -m unittest -v test_taches.Tests.test_types
python -m unittest -v
```

- **A3-2.8.2** test_types réussit encore. test_bornes échoue sur 1. Transmettez cet échec à l’agent avec la consigne ci-dessous. Si nécessaire, rétablissez vous-même `1 <= p`.

**Prompt à copier**

```text
Rétablis uniquement la borne basse inclusive de valide. Garde le contrôle de type exact et tous les tests. Montre la différence et attends ma décision avant toute commande.
```

- **A3-2.8.3** Vérifiez que les deux tests réussissent de nouveau et que seuls taches.py et test_taches.py ont changé. Conservez cette correction dans A03.

```powershell
python -m unittest -v
git --no-pager diff -- taches.py test_taches.py
git status --short -uall
```

## 3. Vérifier le résultat et décider

### 3.1. Rejouer le contrôle indépendant sur votre copie

- **A3-3.1.1** Depuis la racine du projet de travail, lancez le vérificateur fourni. Il charge vos fichiers et compare les résultats à des exemples indépendants.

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
