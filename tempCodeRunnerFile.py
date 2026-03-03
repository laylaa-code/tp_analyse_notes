# main.py

from nettoyage import nettoyer_donnees
from structuration import extraire_matieres, organiser_par_etudiant, organiser_par_groupe
from statistiques import calculer_moyennes
from analyse import detecter_alertes


donnees = [
    ("Sara", "Math", 12, "G1"),
    ("Sara", "Info", 14, "G1"),
    ("Ahmed", "Math", 9, "G2"),
    ("Adam", "Chimie", 18, "G1"),
    ("Sara", "Math", 11, "G1"),
    ("Bouchra", "Info", "abc", "G2"),
    ("", "Math", 10, "G1"),
    ("Yassine", "Info", 22, "G2"),
    ("Ahmed", "Info", 13, "G2"),
    ("Adam", "Math", None, "G1"),
    ("Sara", "Chimie", 16, "G1"),
    ("Adam", "Info", 7, "G1"),
    ("Ahmed", "Math", 9, "G2"),
    ("Hana", "Physique", 15, "G3"),
    ("Hana", "Math", 8, "G3"),
]


# Partie 1
valides, erreurs, doublons = nettoyer_donnees(donnees)

# Partie 2
matieres = extraire_matieres(valides)
etudiants = organiser_par_etudiant(valides)
groupes = organiser_par_groupe(valides)

# Partie 3
moyennes = calculer_moyennes(etudiants)

# Partie 4
alertes = detecter_alertes(etudiants, groupes, matieres)

# Affichage
print("Données valides :", valides)
print("Erreurs :", erreurs)
print("Doublons :", doublons)
print("Matières :", matieres)
print("Moyennes :", moyennes)
print("Alertes :", alertes)