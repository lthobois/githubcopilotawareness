# Préparer les postes

Distribuer l’archive Ateliers de la session. Contrôler le repère `Awareness-2026.12.16` dans VERSION.txt et la présence de Exemples/plan-reference.txt. Pour utiliser le [dépôt GitHub](https://github.com/lthobois/githubcopilotawareness), vérifier au préalable sa concordance avec l’archive. Ne pas mélanger les versions.

Prévoir Visual Studio Code avec Copilot connecté, Git 2 et PowerShell 7. Python 3.12 et sa bibliothèque standard suffisent. Vérifier la commande python, les raccourcis, la politique des outils, les accès au compte et le budget de la session.

Depuis le dossier contenant preparer.py, faire un essai technique dans une copie jetable. Le script crée uniquement un dépôt local isolé et un commit de référence avec une identité pédagogique. Il ne configure aucun dépôt distant : rien de ce qui est fait dans Travaux n’est publié. Garder Projet intact et ne pas ouvrir tout le dossier Atelier comme espace de travail de l’agent.

```powershell
python --version
git --version
python preparer.py 1 --nom pilote
Set-Location Travaux/pilote
python -m unittest -v
```

Un test passe au départ. Avant de préparer A03, faire enregistrer le plan dans Travaux/plan.txt. Vérifier la source annoncée lors de la copie. Si le plan manque ou est vide, le préparateur fournit un exemple. Pour A04, repérer à l’avance un agent ou une skill de planification déjà autorisé et installé depuis un plugin, puis vérifier sa provenance et ses outils. À défaut, prévoir la simulation locale avec Ressource.md. Voir la [documentation des plugins de Visual Studio Code](https://code.visualstudio.com/docs/agent-customization/agent-plugins).

Le préparateur fournit la validation corrigée à partir du quatrième atelier. Le sixième atelier commence avec les règles de la version stable.

Pour la démonstration distante, utiliser un dépôt pédagogique dédié avec une tâche préparée, une branche et une proposition de fusion. Vérifier réseau, budget, compte et accès. Montrer la session, ses journaux puis la révision contrôlée. Si le service manque, parcourir revue.md et faire identifier la révision sans preuve. Si Copilot est indisponible, utiliser les demandes des ateliers et les corrigés comme simulations. Distinguer les manipulations réellement effectuées des résultats de référence.

## Références techniques

- [Agents personnalisés](https://code.visualstudio.com/docs/agent-customization/custom-agents)
- [Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- [Plugins locaux](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)
- [Sessions de l’application](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions)
- [Agent Plan](https://github.com/github/awesome-copilot/blob/main/agents/plan.agent.md)
