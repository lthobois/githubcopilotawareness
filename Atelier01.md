# Atelier 1 — Prendre en main Copilot

Votre première contribution concerne la validation des priorités. Vous explorez le projet, essayez les principales façons de solliciter Copilot, puis distinguez une proposition plausible du comportement réel.

**Repères.**

- **Complétion** : proposition de code pendant la saisie, à accepter, refuser ou parcourir.
- **Chat** : question sur le code, explication, correction ou exemple à partir du contexte fourni.
- **Plan** : démarche étape par étape à relire avant de modifier le code.
- **Agent** : tâche déléguée ; il peut inspecter le projet, modifier plusieurs fichiers et exécuter des commandes ou des tests selon les permissions accordées.
- **Revue** : analyse des changements pour repérer erreurs, risques et améliorations possibles.
- **Paramètres utiles** : activation de Copilot, complétion automatique, modèle, instructions du projet, permissions de l’Agent et gestion des données.

**Livrable attendu.** Une exploration vérifiée, des propositions examinées, des prédictions contrôlées par exécution et une copie de travail intacte.

**Environnement.** Python 3.12 sans paquet externe, Git 2, PowerShell 7 et Visual Studio Code avec Copilot connecté au compte de laboratoire. Utilisez uniquement des données simulées et des dossiers locaux autorisés. Les références en gras identifient chaque tâche en cas de blocage. Vous effectuez les contrôles vous-même.

**Parcours.** Les thématiques 1 à 6 forment le parcours principal. Les approfondissements se réalisent selon le temps disponible.

Les réponses de Copilot varient d’un essai à l’autre. Les résultats attendus décrits ici portent sur les fichiers et le terminal, qui servent de référence.

## 1. Récupérer le dépôt et préparer une copie

### 1.1. Cloner githubcopilotawareness et contrôler les outils

- **A1-1.1.1** Ouvrez PowerShell et vérifiez que les trois outils répondent.

```powershell
git --version
python --version
code --version
```

- **A1-1.1.2** Placez-vous dans un dossier personnel au chemin court, hors d’un autre dépôt Git, puis clonez le dépôt des ateliers.

```powershell
git clone https://github.com/lthobois/githubcopilotawareness.git
Set-Location githubcopilotawareness
Get-ChildItem
```

- **A1-1.1.3** **Résultat attendu.** La liste contient preparer.py, controler.py, les fiches Atelier01.md à Atelier06.md et le dossier Projet. Si le dossier githubcopilotawareness existe déjà, ne le clonez pas à nouveau : entrez dedans et lancez `git pull --ff-only`.

### 1.2. Créer le dossier A01 et contrôler le dépôt de départ

- **A1-1.2.1** Dans le dossier githubcopilotawareness, créez votre copie. Le script crée un dépôt Git local avec une révision de référence. Si A01 existe déjà, conservez-le, utilisez `python preparer.py 1 --nom essai2` puis ouvrez Travaux/essai2.

```powershell
python preparer.py 1
Set-Location Travaux/A01
```

- **A1-1.2.2** Dans Visual Studio Code, ouvrez ce dossier seul par Fichier → Ouvrir le dossier. Dans son terminal intégré, vérifiez le point de départ. Exécutez tous les contrôles de la fiche depuis cette copie.

```powershell
Get-Location
git status --short
git remote -v
python -m unittest -v
```

- **A1-1.2.3** **Résultat attendu.** Le chemin se termine par Travaux\A01. Le statut est vide, aucun dépôt distant n’est listé et la suite exécute un test sans échec. Si aucun test ne démarre, recherchez test_taches.py à la racine ouverte.

![Repérez le menu d’état de Copilot et le compte actif.](Illustrations/A01.png)

*Repérez le menu d’état de Copilot et le compte actif. [Capture Microsoft](https://github.com/microsoft/vscode-docs/blob/ffc214f3407c04725ce6d51239a2ea49f925dc3e/docs/agents/images/optimize-usage-guide/copilot-status-dashboard.png). Les libellés peuvent varier.*

## 2. Explorer le projet avec le chat

### 2.1. Repérer l’activation, les suggestions, les modèles et les autorisations

- **A1-2.1.1** Ouvrez taches.py. Dans la barre d’état, vérifiez que Copilot est connecté et actif, puis repérez les informations de consommation accessibles. N’activez pas une fonction bloquée par la politique du compte.
- **A1-2.1.2** Dans les paramètres (Ctrl+,), recherchez les suggestions en ligne et vérifiez leur activation pour Python. Si elles sont désactivées et que vous êtes autorisé à le faire, activez-les pour l’exercice.
- **A1-2.1.3** Ouvrez le chat avec Ctrl+Alt+I. Repérez l’ajout de contexte et le sélecteur de modèle ; choisissez un modèle disponible pour cette session.
- **A1-2.1.4** Dans le sélecteur des modes, repérez Chat, Plan et Agent. Saisissez `/` pour voir les commandes disponibles, notamment `/plan` et `/clear`, sans les envoyer.
- **A1-2.1.5** Ouvrez `.github/copilot-instructions.md` et lisez les consignes du projet. Dans le mode Agent, repérez la liste des outils et les demandes de confirmation ; gardez les confirmations actives et n’accordez que les permissions nécessaires.
- **A1-2.1.6** Consultez [les paramètres Copilot du compte](https://github.com/settings/copilot) et repérez les contrôles de données disponibles. N’y changez aucun réglage.
- **A1-2.1.7** **Résultat attendu.** Vous savez où vérifier l’activation, la complétion, le modèle, les instructions, les outils autorisés et les choix de données. Les options varient selon le compte et la version ; une politique d’organisation peut imposer certains réglages.

### 2.2. Cartographier le projet et vérifier les références citées

- **A1-2.2.1** En mode Ask s’il est proposé, envoyez la demande suivante.

**Prompt à copier**

```text
En lecture seule, présente les fichiers de ce projet en une ligne chacun. Indique quelle fonction n'est pas encore développée et cite le fichier et la ligne.
```

- **A1-2.2.2** Comparez la réponse à la liste réelle des fichiers et à la recherche dans le code. Ouvrez chaque référence citée.

```powershell
git ls-files
git grep -n NotImplementedError -- '*.py'
```

- **A1-2.2.3** **Résultat attendu.** Seule la fonction ordre, dans taches.py, n’est pas développée. Les dossiers .github contiennent aussi des ressources Copilot, étudiées à l’atelier 4. Un fichier cité mais absent de la liste est une erreur de la réponse.

### 2.3. Joindre le contrat et la sélection au chat

- **A1-2.3.1** Démarrez une conversation neuve avec `/clear`. Sélectionnez la fonction valide dans l’éditeur, puis saisissez `#selection` dans le chat. Ajoutez le fichier REGLES.md en saisissant `#REGLES.md` ou avec le bouton d’ajout de contexte.

**Prompt à copier**

```text
Explique ce que la sélection fait pour True. Distingue ce que REGLES.md dit explicitement de ce qui reste à confirmer. À titre d'exemple seulement, propose une correction si les booléens doivent être refusés et un test pour la vérifier. Ne modifie rien.
```

- **A1-2.3.2** Vérifiez dans la liste des références de la réponse que les deux éléments joints ont été utilisés.
- **A1-2.3.3** **Résultat attendu.** La règle écrit des priorités numériques de 1 à 3 incluses et un classement à développer. Elle ne dit rien des booléens, des flottants ni des textes : toute affirmation à leur sujet est une hypothèse.

## 3. Manipuler la complétion et le chat en ligne

### 3.1. Comparer complétion acceptée et proposition rejetée

- **A1-3.1.1** En fin de taches.py, saisissez `# Vérifier la priorité 4` puis, à la ligne, commencez `assert`. Attendez la proposition grisée.
- **A1-3.1.2** Survolez la proposition. Si la barre affiche des flèches, parcourez les variantes. Ajoutez un seul mot avec Ctrl+Flèche droite, puis écartez le reste avec Échap.
- **A1-3.1.3** Effacez le mot inséré et recommencez. Écartez avec Échap une proposition qui attend True pour 4, acceptez avec Tab une expression correcte. Sans suggestion, saisissez `assert not valide(4)`. Enregistrez puis lancez le fichier.

```powershell
python taches.py
```

- **A1-3.1.4** Une assertion correcte ne produit aucun texte. Si vous obtenez AssertionError, examinez la négation. Le contrôle porte sur une entrée hors intervalle.

![Distinguez le texte saisi de la proposition grisée.](Illustrations/A01b.png)

*Distinguez le texte saisi de la proposition grisée. [Capture Microsoft](https://github.com/microsoft/vscode-docs/blob/ffc214f3407c04725ce6d51239a2ea49f925dc3e/docs/agents/images/prompt-engineering-guide/copilot-suggestion-console-log.png). Les libellés peuvent varier.*

### 3.2. Guider une fonction d’essai par un commentaire

- **A1-3.2.1** Créez le fichier essai.py, saisissez le commentaire ci-dessous, passez à la ligne et laissez Copilot proposer la fonction. Lisez-la entièrement avant de l’accepter.

```python
# libelle(p) renvoie "basse" pour 1, "normale" pour 2, "haute" pour 3 et lève ValueError sinon
```

- **A1-3.2.2** Sans proposition, saisissez cette version de repli.

```python
def libelle(p):
    noms = {1: "basse", 2: "normale", 3: "haute"}
    if p not in noms:
        raise ValueError(p)
    return noms[p]
```

- **A1-3.2.3** Enregistrez, puis contrôlez les cas nominaux et un cas hors intervalle.

```powershell
python -c "from essai import libelle; print(libelle(1), libelle(2), libelle(3))"
python -c "from essai import libelle; libelle(4)"
```

- **A1-3.2.4** La première commande doit afficher `basse normale haute` et la seconde se terminer par ValueError. Corrigez la proposition si ce n’est pas le cas.
- **A1-3.2.5** Testez une entrée que votre commentaire ne mentionne pas.

```powershell
python -c "from essai import libelle; print(libelle(True))"
```

- **A1-3.2.6** Avec la version de repli, la commande affiche `basse`. Une autre proposition peut lever ValueError. Dans les deux cas, le comportement vient du code accepté et non du commentaire, qui était muet sur ce point.
- **A1-3.2.7** **Nettoyage optionnel.** Après avoir vérifié les résultats, supprimez le fichier d’essai créé pour cette manipulation.

```powershell
Remove-Item essai.py
git status --short
```

### 3.3. Demander une documentation par le chat en ligne puis la refuser

- **A1-3.3.1** Dans taches.py, sélectionnez la fonction valide et ouvrez le chat en ligne avec Ctrl+I.

**Prompt à copier**

```text
Ajoute une docstring qui décrit le comportement actuel de la fonction, sans modifier son code.
```

- **A1-3.3.2** Lisez la différence proposée. Vérifiez que le code est inchangé et cherchez une promesse non tenue, par exemple « accepte uniquement des entiers ».
- **A1-3.3.3** Refusez la proposition avec le bouton d’annulation affiché. Si elle a déjà été appliquée, utilisez Ctrl+Z. Il ne doit rester que votre commentaire et votre assertion de l’action 3.1.

```powershell
git diff -- taches.py
```

## 4. Confronter les réponses au comportement réel

### 4.1. Prédire puis exécuter valide sur sept valeurs

- **A1-4.1.1** Sélectionnez la fonction valide, ouvrez une conversation neuve et demandez une prédiction avant toute exécution.

**Prompt à copier**

```text
Lis uniquement #selection. Sans exécuter de commande, donne dans un tableau le résultat pour 0, 1, 3, 4, True, False et 2.0. Justifie chaque ligne.
```

- **A1-4.1.2** Exécutez la fonction sur les mêmes valeurs et comparez ligne par ligne.

```powershell
python -c "from taches import valide; [print(repr(v), valide(v)) for v in (0, 1, 3, 4, True, False, 2.0)]"
```

- **A1-4.1.3** **Résultat attendu.** Si le chat diverge du tableau suivant, demandez-lui la ligne de code qui fonde sa réponse.

| Entrée | 0 | 1 | 3 | 4 | True | False | 2.0 |
|---|---|---|---|---|---|---|---|
| Résultat | False | True | True | False | True | False | True |

True se comporte comme 1 et 2.0 est compris entre les bornes : l’intervalle seul ne teste pas le type.

### 4.2. Faire expliquer une erreur provoquée par une chaîne

- **A1-4.2.1** Appelez la fonction avec un texte. Une erreur est attendue.

```powershell
python -c "from taches import valide; valide('2')"
```

- **A1-4.2.2** Copiez les dernières lignes de l’erreur dans le chat.

**Prompt à copier**

```text
Explique cette erreur à partir de la fonction valide. Propose une entrée différente qui la provoque aussi. Ne modifie rien.
```

- **A1-4.2.3** Vérifiez l’entrée proposée dans le terminal, par la même commande. **Résultat attendu.** TypeError vient de la comparaison entre un nombre et un texte. None provoque aussi une TypeError.

### 4.3. Mesurer ce que le test initial couvre réellement

- **A1-4.3.1** Joignez test_taches.py et taches.py au chat.

**Prompt à copier**

```text
Liste les valeurs réellement testées, puis trois cas absents qui révéleraient un défaut. Cite la ligne de chaque valeur testée. N'écris aucun fichier.
```

- **A1-4.3.2** Ouvrez test_taches.py et vérifiez la liste. **Résultat attendu.** Seuls les entiers 1, 2, 3, 0 et 4 sont testés. La suite réussit alors que True et 2.0 sont acceptés : un test vert ne prouve que les cas qu’il exécute.

## 5. Préparer, déléguer et relire une tâche avec Copilot

### 5.1. Demander un plan de test sans le faire exécuter

- **A1-5.1.1** Ouvrez une conversation neuve et envoyez la demande suivante. Sans la commande `/plan`, choisissez le mode Plan s’il est proposé.

**Prompt à copier**

```text
/plan Pour cet exercice, le contrat est que seuls les objets de type int exact compris entre 1 et 3 sont valides ; bool est refusé. Propose une démarche limitée à taches.py et test_taches.py, avec les cas de test et la commande de vérification. Ne modifie aucun fichier.
```

- **A1-5.1.2** Lisez le plan : fichiers visés, ordre des étapes, décision sur les booléens et commande de vérification. Contrôlez que cette hypothèse pédagogique est distincte du texte actuel de REGLES.md.
- **A1-5.1.3** Vérifiez que le plan n’a modifié aucun fichier. Seul taches.py peut encore apparaître, à cause de votre essai de l’action 3.1.

```powershell
git status --short
```

### 5.2. Confier une correction bornée à l’Agent et exécuter les tests

- **A1-5.2.1** Dans une nouvelle conversation, sélectionnez le mode Agent et envoyez la tâche ci-dessous. Le mode Agent peut lire le projet, modifier plusieurs fichiers et utiliser des outils selon les permissions accordées.

**Prompt à copier**

```text
Dans cette copie isolée, applique le plan validé. Pour l'exercice, seuls les objets de type int exact de 1 à 3 sont valides ; bool est refusé. Modifie uniquement taches.py et test_taches.py, ajoute des tests ciblés, puis demande mon approbation avant d'exécuter python -m unittest -v. N'installe rien, n'accède pas au réseau et ne crée aucun autre fichier. Arrête-toi si une décision non couverte est nécessaire.
```

- **A1-5.2.2** Examinez chaque fichier proposé et chaque demande d’autorisation. N’approuvez que les modifications des deux fichiers indiqués et la commande de tests prévue ; refusez toute installation, accès réseau ou autre commande.
- **A1-5.2.3** **Résultat attendu.** La fonction rejette True et False, accepte 1, 2 et 3, et refuse 0 et 4. La suite passe. Vérifiez le code, les tests et la liste des fichiers modifiés : le compte rendu de l’Agent ne remplace pas ces contrôles.

### 5.3. Demander une revue des changements et vérifier les observations

- **A1-5.3.1** Copiez les différences des deux fichiers depuis le contrôle de code source ou cette commande, puis collez-les dans Copilot Chat avec la demande ci-dessous.

```powershell
git --no-pager diff -- taches.py test_taches.py
```

**Prompt à copier**

```text
Analyse uniquement le diff que je viens de fournir. Recherche les erreurs, les risques et les améliorations possibles. Cite le fichier et la ligne pour chaque remarque. Ne modifie aucun fichier et n'exécute aucune commande.
```

- **A1-5.3.2** Vérifiez chaque remarque dans le diff et dans les tests. Écartez une observation qui ne s’appuie pas sur les changements ou qui contredit le résultat vérifié.
- **A1-5.3.3** **Résultat attendu.** Vous savez demander une analyse des changements puis décider vous-même quelles observations sont fondées.

### 5.4. Obtenir une commande de recherche et la relire avant de l’exécuter

- **A1-5.4.1** Cliquez dans le terminal intégré et ouvrez le chat du terminal avec Ctrl+I. Si cette fonction est absente, utilisez le chat.

**Prompt à copier**

```text
Donne une commande PowerShell en lecture seule qui affiche, avec leur numéro, les lignes des fichiers Python de ce dossier contenant le mot valide.
```

- **A1-5.4.2** Lisez la commande avant de l’exécuter. Refusez-la si elle écrit, supprime, installe ou accède au réseau.
- **A1-5.4.3** Comparez son résultat à la recherche de référence, qui trouve la définition dans taches.py ainsi que l’import et les appels dans test_taches.py. Votre assertion de l’action 3.1 apparaît aussi.

```powershell
git grep -n valide -- '*.py'
```

## 6. Retirer les essais, vérifier et décider

### 6.1. Restaurer la copie de départ

- **A1-6.1.1** Dans le contrôle de code source, relisez les différences de taches.py et test_taches.py et vérifiez qu’elles correspondent aux essais des actions 3.1 et 5.2.
- **A1-6.1.2** **Nettoyage optionnel, recommandé pour retrouver la copie initiale.** Après avoir vérifié ces différences, restaurez uniquement les deux fichiers suivis ; cette commande supprime les essais qui y ont été faits.

```powershell
git restore -- taches.py test_taches.py
```

- **A1-6.1.3** Vérifiez l’état de la copie.

```powershell
git diff -- taches.py test_taches.py
git status --short -uall
```

- **A1-6.1.4** Après le nettoyage, les deux commandes ne doivent afficher aucune ligne. Si vous conservez les essais, le statut doit montrer uniquement les fichiers modifiés dans les actions 3.1 et 5.2.

### 6.2. Rejouer le contrôle indépendant

- **A1-6.2.1** Depuis la racine de A01, lancez le vérificateur fourni. Il charge vos fichiers et compare les résultats à des exemples indépendants.

```powershell
python ../../controler.py initial
$LASTEXITCODE
```

- **A1-6.2.2** Le code attendu est 0. En cas d’écart, reprenez la première entrée en défaut. Ce script ne mesure ni les décisions de Copilot ni l’état des services distants.

### 6.3. Comparer vos décisions au corrigé

- **A1-6.3.1** Répondez pour vous-même aux trois questions avant de lire le corrigé : une proposition acceptée vaut-elle validation ? Qu’apporte le contexte joint ? Que prouve la suite de tests actuelle ?

**Corrigé raisonné.**

- Une proposition acceptée est seulement insérée dans le fichier. Seule l’exécution a confirmé le rejet de 4 et révélé que True passe encore.
- Le contexte joint permet de relier la réponse à la règle et au code. Il ne transforme pas une hypothèse en règle écrite et ne remplace pas l’exécution.
- La suite actuelle prouve le comportement pour les entiers 0 à 4, pas pour les autres types.

### 6.4. Approfondir le cas de référence (facultatif)

- **A1-6.4.1** Posez la question de l’action 4.1 à un autre modèle, si le sélecteur en propose un, et comparez les deux réponses au tableau exécuté.
- **A1-6.4.2** Comparez 0, 3 et 4 en une seule commande. La suite attendue est False, True, False.

```powershell
python -c "from taches import valide; print(valide(0), valide(3), valide(4))"
```
