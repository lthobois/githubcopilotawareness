"""Comparer le projet courant aux exemples de référence sans modifier les tests."""
import argparse
from copy import deepcopy
import importlib.util
import json
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("cible", choices=["initial", "validation", "stable", "nom", "ticket", "catalogue"])
mode = p.parse_args().cible
racine = Path.cwd()
def exiger(condition, message):
    if not condition:
        raise SystemExit("ÉCART — " + message)
if mode == "catalogue":
    base = racine / "Catalogue"
    def lire(f):
        exiger(f.is_file(), f"Fichier absent {f}")
        return json.loads(f.read_text(encoding="utf-8-sig"))
    liste = lire(base / ".github/plugin/marketplace.json")
    exiger(liste["name"] == "atelier-local" and len(liste["plugins"]) == 1, "Catalogue inattendu")
    entree = liste["plugins"][0]
    exiger(entree["source"] == "./plugins/controle", "Chemin relatif attendu ./plugins/controle")
    dossier = base / entree["source"]
    plugin = lire(dossier / "plugin.json")
    exiger(entree["name"] == plugin["name"] == "controle", "Noms différents")
    exiger(plugin["version"] == entree["version"], "Versions différentes")
    for cle, nom in [("agents", "controle-ordre.agent.md"), ("skills", "verifier-taches/SKILL.md")]:
        exiger(plugin[cle].strip("/") == cle, "Répertoire incorrect pour " + cle)
        src = racine / ".github" / cle / nom
        dst = dossier / cle / nom
        exiger(dst.is_file() and src.read_bytes() == dst.read_bytes(), "Copie absente ou différente " + nom)
    print("Catalogue local conforme", plugin["version"], "— installation à vérifier séparément")
    raise SystemExit(0)

exiger((racine / "taches.py").is_file(), "Ouvrir la copie qui contient taches.py")
spec = importlib.util.spec_from_file_location("projet", racine / "taches.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
def verifier(nom, obtenu, attendu):
    exiger(type(obtenu) is type(attendu) and obtenu == attendu, f"{nom} : reçu {obtenu!r}, attendu {attendu!r}")
    print("OK", nom, repr(obtenu))
for valeur in [0, 1, 2, 3, 4, True, 2.0, False, "2", None, []]:
    if mode == "initial" and type(valeur) not in (int, float, bool):
        continue
    attendu = (mode == "initial" or type(valeur) is int) and 1 <= valeur <= 3
    verifier(f"valide({valeur!r})", m.valide(valeur), attendu)
if mode in ("initial", "validation"):
    raise SystemExit(0)
def ordonner(lot):
    avant = deepcopy(lot)
    try:
        return m.ordre(lot)
    finally:
        exiger(lot == avant, f"Entrée modifiée par ordre pour {avant!r}")


cas = [("A",1,[]), ("B",3,["A"]), ("C",2,[])]
verifier("priorité", ordonner(cas), ["C","A","B"])
verifier("vide", ordonner([]), [])
verifier("égalité", ordonner([("C",2,[]),("A",2,[])]), ["C","A"] if mode=="stable" else ["A","C"])
verifier("recalcul", ordonner([("C",1,[]),("B",3,["A"]),("A",2,[])]), ["A","B","C"])
verifier("deux prérequis", ordonner([("B",3,["A","C"]),("A",2,[]),("C",1,[])]), ["A","C","B"])
for nom, lot in [("cycle",[("A",1,["B"]),("B",2,["A"])]),("Z",[("A",1,["Z"])]),("Y",[("A",1,["Y"])])]:
    try:
        ordonner(lot)
    except ValueError as erreur:
        if mode == "ticket" and nom != "cycle":
            exiger(nom in str(erreur), f"Le message doit citer {nom}")
        print("OK", nom, str(erreur))
    else:
        raise SystemExit("ÉCART — ValueError attendue pour " + nom)
