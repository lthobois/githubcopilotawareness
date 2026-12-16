Seuls les entiers de 1 à 3 inclus sont admis. Toute autre valeur donne False, y compris les booléens.
Chaque tâche est un triplet (nom unique, priorité déjà validée, liste des noms requis). Les noms sont des lettres majuscules simples. Renvoyer les noms sans modifier l’entrée. Après chaque choix, recalculer les tâches dont tous les prérequis sont terminés. Parmi elles, prendre la priorité la plus élevée. Si aucune tâche restante ne peut démarrer, lever ValueError. Tableau vide en entrée, liste vide en sortie.
À égalité, départager par nom croissant.
