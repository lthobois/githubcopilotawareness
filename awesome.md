# 1. Présenter Awesome Copilot

- 🌐 [Site officiel Awesome Copilot](https://awesome-copilot.github.com/)
- 📦 [Dépôt GitHub](https://github.com/github/awesome-copilot)

Awesome Copilot est une bibliothèque communautaire permettant de personnaliser et d'enrichir GitHub Copilot. [GitHub](https://github.com/github/awesome-copilot?locale=en-US\&utm_source=chatgpt.com)

| Composant | Objectif |
|---|---|
| Instructions | Imposer des conventions de développement |
| Agents | Spécialiser Copilot dans un métier |
| Skills | Ajouter des compétences spécifiques |
| Plugins | Regrouper plusieurs personnalisations |
| MCP | Connecter Copilot à des outils externes |

# 2. Démo n°1 — Avant et après personnalisation

**Durée estimée de 5 minutes.**

## Étape 1 — Créer un environnement vierge

Dans PowerShell :

```powershell
New-Item -ItemType Directory -Path C:\DemoCopilot
Set-Location C:\DemoCopilot

git init

New-Item -ItemType File -Path Demo.ps1

code .
```

## Étape 2 — Interroger Copilot sans personnalisation

Ouvrez `Demo.ps1`, puis Copilot Chat avec `Ctrl + Alt + I`.

Utilisez ce prompt :

```text
Crée une fonction PowerShell qui récupère les services
Windows arrêtés dont le démarrage est automatique
et exporte le résultat dans un fichier CSV.
```

Conservez le résultat pour pouvoir le comparer.

## Étape 3 — Installer les instructions Awesome Copilot

Montrez aux participants le fichier suivant :

👉 [PowerShell Best Practices – Awesome Copilot](https://github.com/github/awesome-copilot/blob/main/instructions/powershell.instructions.md)

Puis téléchargez-le directement dans votre projet.

```powershell
$Path = '.github/instructions'

New-Item -ItemType Directory -Path $Path -Force

$Uri = 'https://raw.githubusercontent.com/github/awesome-copilot/main/instructions/powershell.instructions.md'

Invoke-WebRequest -Uri $Uri `
    -OutFile "$Path/powershell.instructions.md"
```

Vous obtenez la structure suivante :

```text
📁 DemoCopilot
 ├── 📁 .github
 │    └── 📁 instructions
 │         └── powershell.instructions.md
 └── Demo.ps1
```

Ouvrez le fichier Markdown et expliquez le rôle de la propriété `applyTo`, qui détermine les fichiers auxquels les instructions s'appliquent automatiquement. [GitHub](https://github.com/github/awesome-copilot/blob/main/instructions/powershell.instructions.md?utm_source=chatgpt.com)

## Étape 4 — Rejouer exactement le même prompt

- Ouvrez une nouvelle conversation Copilot.
- Utilisez le même modèle.
- Repartez d'un fichier PowerShell vide.
- Soumettez exactement la même demande.

## Étape 5 — Comparer les résultats

Voici les éléments à examiner avec les participants.

| Critère | Sans instructions | Avec instructions |
|---|---|---|
| Convention Verb-Noun | Variable | Encouragée |
| `[CmdletBinding()]` | Variable | Encouragé |
| Typage des paramètres | Variable | Renforcé |
| Gestion des erreurs | Variable | Plus structurée |
| Documentation | Variable | Plus complète |
| Utilisation des alias | Possible | Limitée |
| Maintenabilité | Variable | Généralement améliorée |

Les résultats restent probabilistes. Vérifiez également les instructions utilisées dans les références de la réponse Copilot lorsqu'elles sont affichées.

# 3. Démo n°2 — Imposer les standards de l'entreprise

**Durée estimée de 3 minutes.**

C'est probablement la partie la plus parlante pour un public professionnel.

Créez un fichier `.github/copilot-instructions.md`.

```powershell
@'
# Standards de développement de notre entreprise

- Toujours répondre en français.
- Utiliser PowerShell 7.4 minimum.
- Ne jamais utiliser d'alias PowerShell.
- Documenter chaque fonction avec une aide intégrée.
- Ajouter systématiquement deux exemples d'utilisation.
- Utiliser une gestion des erreurs avec Try/Catch.
- Utiliser Write-Verbose pour les messages de diagnostic.
- Préfixer les noms des fonctions avec le nom métier Contoso
  après le verbe, par exemple Get-ContosoService.
- Ne jamais utiliser Write-Host.
- Proposer des tests unitaires avec Pester.
'@ | Set-Content -Path .github/copilot-instructions.md -Encoding utf8
```

Lancez une nouvelle conversation avec un prompt volontairement minimaliste.

```text
Crée une fonction qui retourne les informations
sur les disques locaux.
```

Le résultat attendu devrait notamment comporter une fonction de ce type :

```powershell
function Get-ContosoDisk {
    [CmdletBinding()]
    param()

    # ...
}
```

**Le message pédagogique à faire passer** est que les développeurs peuvent partager leurs conventions via Git, sans devoir les répéter dans chaque prompt.

# 4. Démo n°3 — Installer un plugin Awesome Copilot

**Durée estimée de 5 minutes.**

Si GitHub Copilot CLI est installé, ouvrez un terminal PowerShell.

```powershell
copilot plugin marketplace list
```

Awesome Copilot est désormais proposé comme marketplace par défaut. Si nécessaire, vous pouvez l'ajouter manuellement. [GitHub](https://github.com/github/awesome-copilot/blob/main/docs/README.plugins.md?utm_source=chatgpt.com)

```powershell
copilot plugin marketplace add github/awesome-copilot
```

Installez ensuite le plugin Awesome Copilot.

```powershell
copilot plugin install awesome-copilot@awesome-copilot
```

Puis vérifiez son installation.

```powershell
copilot plugin list
```

Vous pouvez alors montrer comment rechercher des personnalisations adaptées à un projet.

- [Catalogue des plugins](https://github.com/github/awesome-copilot/blob/main/docs/README.plugins.md)
- [Documentation du plugin Awesome Copilot](https://github.com/github/awesome-copilot/blob/main/plugins/awesome-copilot/README.md)

# 5. Déroulé pédagogique recommandé

| Temps | Démonstration | Message pédagogique |
|---|---|---|
| 0–2 min | Présentation du catalogue | Réutilisation des ressources communautaires |
| 2–4 min | Génération PowerShell classique | Comportement par défaut |
| 4–7 min | Installation des instructions | Spécialisation technique |
| 7–10 min | Personnalisation Contoso | Gouvernance d'entreprise |
| 10–13 min | Installation d'un plugin | Extensibilité |
| 13–15 min | Questions et synthèse | Industrialisation |

## Ressources complémentaires pour vos formations

- [Catalogue des instructions](https://github.com/github/awesome-copilot/tree/main/instructions)
- [Catalogue des agents](https://github.com/github/awesome-copilot/tree/main/agents)
- [Catalogue des skills](https://github.com/github/awesome-copilot/tree/main/skills)
- [Catalogue des plugins](https://github.com/github/awesome-copilot/tree/main/plugins)
- [Ateliers pratiques GitHub Copilot](https://github.com/github/awesome-copilot/tree/main/website/src/content/docs/learning-hub/copilot-workshops)

**Mon conseil de formateur** — Terminez en montrant que les instructions sont de simples fichiers Markdown versionnables dans Git. C'est souvent le déclic pour comprendre comment déployer des standards de développement à l'échelle d'une équipe.

Les commandes et ressources ont été vérifiées dans la documentation, mais la démonstration n'a pas été exécutée sur votre poste.

**Niveau de confiance** 🟢🟢🟢🟢🟢🟢🟢🟢🟢⚪ **9/10**