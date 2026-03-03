# structuration.py

def extraire_matieres(valides):
    matieres = set()
    for nom, matiere, note, groupe in valides:
        matieres.add(matiere)
    return matieres


def organiser_par_etudiant(valides):
    etudiants = {}

    for nom, matiere, note, groupe in valides:
        if nom not in etudiants:
            etudiants[nom] = {}

        if matiere not in etudiants[nom]:
            etudiants[nom][matiere] = []

        etudiants[nom][matiere].append(note)

    return etudiants


def organiser_par_groupe(valides):
    groupes = {}

    for nom, matiere, note, groupe in valides:
        if groupe not in groupes:
            groupes[groupe] = set()

        groupes[groupe].add(nom)

    return groupes