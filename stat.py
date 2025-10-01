mport sys

if len(sys.argv) < 2:
    print("Usage: python tri.py <fichier>")
    sys.exit(1)

nom_fichier = sys.argv[1]

try:
    with open(nom_fichier, "r") as fichier:
        lignes = fichier.readlines()
        lignes.sort()  # Tri alphabétique en place
        for ligne in lignes:
            print(ligne, end='')  # 'end' évite les sauts de ligne en double
except FileNotFoundError:
    print("Fichier introuvable :", nom_fichier)
except Exception as e:
    print("Erreur :", e)
