def valide(p):
    return type(p) is int and 1 <= p <= 3

def ordre(taches):
    restantes = list(taches)
    resultat = []
    while restantes:
        libres = [t for t in restantes if set(t[2]).issubset(resultat)]
        if not libres:
            raise ValueError("blocage")
        choix = min(libres, key=lambda t: (-t[1], t[0]))
        resultat.append(choix[0])
        restantes.remove(choix)
    return resultat
