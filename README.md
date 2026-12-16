# GitHub Copilot Awareness — Travaux pratiques

Ce dépôt contient les consignes, le projet de départ, les corrigés et les scripts des ateliers.

## Récupérer les ateliers

Dans PowerShell, placez-vous dans un dossier personnel inscriptible, au chemin court et situé hors d’un autre dépôt Git, puis clonez le dépôt.

```powershell
git clone https://github.com/lthobois/githubcopilotawareness.git
Set-Location githubcopilotawareness
```

Si le dépôt est déjà présent, ouvrez PowerShell dans son dossier et récupérez la dernière version :

```powershell
git pull --ff-only
```

## Travailler dans une copie

Le terminal de départ est celui du dossier githubcopilotawareness, qui contient preparer.py. Chaque fiche crée une copie indépendante dans Travaux, avec son propre dépôt Git local sans dépôt distant. Le dossier Travaux est ignoré par le dépôt cloné : vos essais ne sont ni suivis ni publiés, et git pull les conserve.

Ouvrez uniquement la copie indiquée dans Visual Studio Code, et non le dépôt cloné entier : les corrigés restent ainsi en dehors du contexte de l’agent.

Les captures proviennent de Microsoft. Les libellés de l’interface peuvent différer selon la version. Une fois le dépôt cloné, les commandes et les données de référence permettent de travailler sans autre accès au dépôt distant. Une simulation ne valide pas les accès à un service distant.

## Ateliers

- [Atelier 1 — Prendre en main Copilot](Atelier01.md)
- [Atelier 2 — Préparer une règle de validation](Atelier02.md)
- [Atelier 3 — Piloter une modification avec Agent](Atelier03.md)
- [Atelier 4 — Utiliser un agent et une skill](Atelier04.md)
- [Atelier 5 — Décider après une revue assistée](Atelier05.md)
- [Atelier 6 — Construire un ordonnanceur de tâches](Atelier06.md)

## En cas de blocage

Le script refuse de remplacer un dossier existant. Utilisez un nom neuf avec --nom suivi de lettres ou de chiffres, puis ouvrez la nouvelle copie. Signalez la référence de tâche en gras si nécessaire.
