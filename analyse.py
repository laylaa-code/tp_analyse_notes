# analyse.py

from statistiques import moyenne


def detecter_alertes(etudiants, groupes, matieres, seuil=10):

    alertes = {
        "notes_dupliquees": [],
        "profil_incomplet": [],
        "groupes_faibles": [],
        "ecarts_importants": []
    }

    # 1️ Notes multiples dans même matière
    for nom in etudiants:
        for matiere in etudiants[nom]:
            if len(etudiants[nom][matiere]) > 1:
                alertes["notes_dupliquees"].append((nom, matiere))

    # 2️ Profil incomplet
    for nom in etudiants:
        if set(etudiants[nom].keys()) != matieres:
            alertes["profil_incomplet"].append(nom)

    # 3 Groupes faibles
    for groupe in groupes:
        toutes_notes = []

        for nom in groupes[groupe]:
            for matiere in etudiants[nom]:
                toutes_notes.extend(etudiants[nom][matiere])

        if moyenne(toutes_notes) < seuil:
            alertes["groupes_faibles"].append(groupe)

    # 4️ Écarts importants
    for nom in etudiants:
        toutes_notes = []

        for matiere in etudiants[nom]:
            toutes_notes.extend(etudiants[nom][matiere])

        if toutes_notes:
            if max(toutes_notes) - min(toutes_notes) > 10:
                alertes["ecarts_importants"].append(nom)

    return alertes