# statistiques.py

def somme_recursive(liste):
    if not liste:
        return 0
    return liste[0] + somme_recursive(liste[1:])


def moyenne(liste):
    if not liste:
        return 0
    return somme_recursive(liste) / len(liste)


def calculer_moyennes(etudiants):
    moyennes_etudiants = {}

    for nom in etudiants:
        moyennes_etudiants[nom] = {}
        toutes_notes = []

        for matiere in etudiants[nom]:
            notes = etudiants[nom][matiere]
            moyennes_etudiants[nom][matiere] = moyenne(notes)
            toutes_notes.extend(notes)

        moyennes_etudiants[nom]["moyenne_generale"] = moyenne(toutes_notes)

    return moyennes_etudiants