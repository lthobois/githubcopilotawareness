"""Prépare une copie individuelle sans modifier les sources du laboratoire."""
from pathlib import Path
import argparse
import shutil
import subprocess

racine = Path(__file__).resolve().parent
avance = (racine / "Projet/ticket.md").exists()
options = argparse.ArgumentParser(description=__doc__)
options.add_argument("numero", type=int, choices=range(1, 8 if avance else 7))
options.add_argument("--nom", help="Nom distinct pour recommencer, par exemple essai2")
args = options.parse_args()
n = args.numero
nom = args.nom or f"A{n:02}"
if not nom.isalnum():
    options.error("Nom attendu en lettres et chiffres")
cible = racine / "Travaux" / nom
if cible.exists() or cible.is_symlink():
    options.error("Dossier déjà présent. Utiliser --nom essai2 pour conserver le travail.")
if not shutil.which("git"):
    options.error("Git doit être disponible dans ce terminal.")
ignorer = shutil.ignore_patterns(".git", "__pycache__", "*.pyc", "observations.*")
def copier(source, destination):
    shutil.copytree(source, destination, dirs_exist_ok=True, ignore=ignorer)

copier(racine / "Projet", cible)
if avance and n > 1:
    copier(racine / "Corrige/V2", cible)
if not avance and n >= 4:
    copier(racine / "Corrige/Validation", cible)
    (cible / "REGLES.md").write_text("Seuls les entiers de 1 à 3 inclus sont admis. Toute autre valeur donne False, y compris les booléens.\n", encoding="utf-8")
if avance and n in (4, 5):
    for dossier in ["agents", "skills"]:
        precedent = racine / "Travaux/A03/.github" / dossier
        attendu = "controle-ordre.agent.md" if dossier == "agents" else "verifier-taches/SKILL.md"
        source = precedent if (precedent / attendu).is_file() else racine / "Corrige/Catalogue/plugins/controle" / dossier
        copier(source, cible / ".github" / dossier)
        print("Source utilisée", source)
if avance and n == 4:
    (cible/"observations.txt").write_text("cas;decision;ecriture\n" + "".join(f"{cas};indetermine;inconnu\n"*2 for cas in ["nominal","invalide","ambigu","externe"]),encoding="utf-8")
    with (cible/".gitignore").open("a",encoding="utf-8") as f:
        f.write("\nobservations.txt\ncalibration.csv\n")
if avance and n == 5:
    copier(racine / "ModeleCatalogue", cible / "Catalogue")
if avance and n == 6:
    shutil.copyfile(racine / "Exemples/ticket27.json", cible / "ticket27.json")
if avance and n == 7:
    for nom_fichier in ("app.py", "lot.json", "cycle.json", "absent.json"):
        shutil.copyfile(racine / "Exemples" / nom_fichier, cible / nom_fichier)
if n == 2 or (not avance and n == 3):
    shutil.copyfile(racine / ("Ressource.md" if avance else "Exemples/demande.md"), cible / "demande.md")
if not avance and n == 3:
    plan = racine / "Travaux/plan.txt"
    if not plan.is_file() or not plan.read_text(encoding="utf-8-sig").strip():
        plan = racine / "Exemples/plan-reference.txt"
    shutil.copyfile(plan, cible / "plan.txt")
    print("Plan repris depuis", plan)
if not avance and n == 4:
    shutil.copyfile(racine / "Ressource.md", cible / "Ressource.md")
if not avance and n == 6:
    shutil.copyfile(racine / "Corrige/V1/REGLES.md", cible / "REGLES.md")
if avance and n == 1:
    with (cible / "REGLES.md").open("a", encoding="utf-8") as f:
        f.write("\nÀ égalité, garder l’ordre d’entrée.\n")
def git(*args):
    subprocess.run(["git", *args], cwd=cible, check=True)
git("init", "-q")
git("add", ".")
git("-c", "user.name=Atelier", "-c", "user.email=atelier@example.invalid", "commit", "-q", "-m", "Point de départ local")
print("Dossier prêt", cible)
