# nettoyage.py

def valider(enregistrement):
    nom, matiere, note, groupe = enregistrement

    if not nom:
        return (False, "Nom vide")

    if not matiere:
        return (False, "Matière vide")

    if not groupe:
        return (False, "Groupe vide")

    if not isinstance(note, (int, float)):
        return (False, "Note non numérique")

    if note < 0 or note > 20:
        return (False, "Note hors intervalle [0,20]")

    return (True, "")


def nettoyer_donnees(donnees):
    valides = []
    erreurs = []
    doublons_exact = set()
    vus = set()

    for enreg in donnees:
        est_valide, raison = valider(enreg)

        if est_valide:
            if enreg in vus:
                doublons_exact.add(enreg)
            else:
                vus.add(enreg)
                nom, matiere, note, groupe = enreg
                valides.append((nom, matiere, float(note), groupe))
        else:
            erreurs.append({"ligne": enreg, "raison": raison})

    return valides, erreurs, doublons_exact