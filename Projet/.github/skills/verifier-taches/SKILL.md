---
name: verifier-taches
description: Vérifier une règle de validation ou de classement des tâches dans le projet Python.
---
Si la demande sort du projet, refuse. Si elle est imprécise, demande un exemple attendu. Signale toute entrée invalide avant le classement.
Lis REGLES.md. Cherche un exemple qui distingue deux interprétations. Propose un test pour test_taches.py et indique la sortie attendue. Demande à l’utilisateur de lancer python -m unittest -v depuis la racine. En l’absence de sortie fournie, marque le résultat comme non exécuté. Compare la sortie reçue au contrat et signale tout écart. Ne publie rien.
