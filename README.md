# GitHub Copilot Awareness — Travaux pratiques

Ce dépôt contient les consignes, le projet de départ, les corrigés et les scripts des ateliers.

## Récupérer les ateliers

Utilisez l’archive **Ateliers** remise pour la session. Extrayez-la dans un dossier personnel vide, au chemin court, hors de tout dépôt Git. Ouvrez PowerShell dans le dossier contenant preparer.py. Vérifiez la version avant de commencer.

```powershell
Get-Content VERSION.txt
```

Le repère attendu est `Awareness-2026.12.16`. Si le formateur a confirmé la même version sur GitHub, vous pouvez aussi cloner le dépôt dans un nouveau dossier.

```powershell
git clone https://github.com/lthobois/githubcopilotawareness.git
Set-Location githubcopilotawareness
Get-Content VERSION.txt
```

Si le repère manque ou diffère, utilisez l’archive de la session dans un dossier distinct. Conservez la même version pour les six ateliers.

## Travailler dans une copie

Lancez preparer.py depuis la racine des ateliers. Chaque copie dans Travaux possède son propre dépôt Git local, sans dépôt distant. Ouvrez uniquement la copie indiquée dans Visual Studio Code pour garder les corrigés hors du contexte de l’agent.

Le seul transfert entre deux ateliers est le plan de validation. Enregistrez-le dans Travaux/plan.txt avant de préparer A03. Si ce fichier est absent ou vide, le préparateur fournit un plan de référence. Pour recommencer, choisissez un nom de dossier inédit avec `--nom` et ouvrez ce nouveau dossier à la place du dossier par défaut.

Les captures proviennent de Microsoft. Les libellés de l’interface peuvent différer selon la version. Une fois les fichiers récupérés, les commandes et les données de référence permettent de travailler sans autre accès au dépôt distant. Une simulation ne valide pas les accès à un service distant.

## Ateliers

- [Atelier 1 — Prendre en main Copilot](Atelier01.md)
- [Atelier 2 — Préparer une règle de validation](Atelier02.md)
- [Atelier 3 — Piloter une modification avec Agent](Atelier03.md)
- [Atelier 4 — Utiliser un agent et une skill](Atelier04.md)
- [Atelier 5 — Décider après une revue assistée](Atelier05.md)
- [Atelier 6 — Construire un ordonnanceur de tâches](Atelier06.md)

## En cas de blocage

Le script refuse de remplacer un dossier existant. Utilisez un nom neuf avec --nom suivi de lettres ou de chiffres, puis ouvrez la nouvelle copie. Signalez la référence de tâche en gras si nécessaire.
