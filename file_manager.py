import os
import shutil

# =============================================================
#  CONFIGURATION — modifie ces valeurs selon ta situation
# =============================================================

# Chemin du dossier qui contient tous tes fichiers en vrac
# Exemples :
#   Windows : r"C:\Users\TonNom\Documents\Cours"
#   Mac/Linux : "/home/tonnom/Documents/Cours"
DOSSIER_SOURCE = "/home/larper/Downloads"

# Dictionnaire de correspondance : mot-clé → nom du dossier de destination
# La clé est un mot qui peut apparaître dans le nom du fichier (insensible à la casse)
# La valeur est le nom du dossier qui sera créé
MATIERES = {
    # --- Calculus / Maths ---
    "calculus"   : "Calculus",
    "calc"       : "Calculus",
    "math"       : "Calculus",
    "maths"      : "Calculus",
    "algebre"    : "Calculus",
    "algebra"    : "Calculus",

    # --- Physique ---
    "physics"    : "Physique",
    "physique"   : "Physique",
    "phys"       : "Physique",
    "mecanique"  : "Physique",
    "mechanic"   : "Physique",
    "thermodynamic" : "Physique",
    "electro"    : "Physique",
    "gauss" : "Physique",
    #--- Linear Algebra ---
    "linear" :  "Linear",
    "gaussian": "Linear",
    "matrices" : "Linear",
    "algebra"    : "Linear",
    "matrix"    : "Linear",

    #--- Digital logic ---
    "logic" : "Digital logic",
    #---computer science---
    "cs":"computer science",
    "C":"computer science",
    
    #imgs
    "png":"imgs",
    "jpeg":"imgs",
    "jpg":"imgs",
    #isos    
    "iso":"isos",
    "img":"isos",

    #videos
    "mp4":"videos downloads",
    "avi":"videos downloads",
    "mkv":"videos downloads",




}

# =============================================================
#  SCRIPT PRINCIPAL — pas besoin de modifier en dessous
# =============================================================

def trier_cours(dossier_source, matieres):
    """
    Parcourt tous les fichiers du dossier source et les déplace
    dans des sous-dossiers selon leur matière détectée.
    Les fichiers non reconnus sont mis dans un dossier 'Autres'.
    """

    # Vérifie que le dossier source existe bien
    if not os.path.exists(dossier_source):
        print(f" Dossier introuvable : {dossier_source}")
        return

    # Compteurs pour le résumé final
    deplacements = 0
    non_reconnus = []

    # On récupère la liste de tous les fichiers (pas les sous-dossiers)
    fichiers = [
        f for f in os.listdir(dossier_source)
        if os.path.isfile(os.path.join(dossier_source, f))
    ]

    print(f" {len(fichiers)} fichier(s) trouvé(s) dans '{dossier_source}'\n")

    for fichier in fichiers:
        nom = fichier.lower()  # on passe en minuscules pour comparer sans souci de casse
        dossier_cible = None

        # On cherche si un mot-clé apparaît dans le nom du fichier
        for mot_cle, matiere in matieres.items():
            if mot_cle in nom:
                dossier_cible = matiere
                break  # on s'arrête au premier mot-clé trouvé

        # Si aucun mot-clé reconnu, on met dans "Autres"
        if dossier_cible is None:
            dossier_cible = dossier_source
            non_reconnus.append(fichier)

        # On crée le sous-dossier de destination s'il n'existe pas encore
        chemin_destination = os.path.join(dossier_source, dossier_cible)
        os.makedirs(chemin_destination, exist_ok=True)

        # On déplace le fichier
        chemin_source_complet = os.path.join(dossier_source, fichier)
        chemin_dest_complet   = os.path.join(chemin_destination, fichier)

        # Si un fichier du même nom existe déjà dans la destination, on ne l'écrase pas
        if os.path.exists(chemin_dest_complet):
            print(f" Ignoré (déjà existant) : {fichier} → {dossier_cible}/")
            continue

        shutil.move(chemin_source_complet, chemin_dest_complet)
        print(f"{fichier}  →  {dossier_cible}/")
        deplacements += 1

    # Résumé final
    print(f"\n{'='*50}")
    print(f"✔️  {deplacements} fichier(s) déplacé(s) avec succès.")
    if non_reconnus:
        print(f" {len(non_reconnus)} fichier(s) non reconnu(s) placé(s) dans 'Autres' :")
        for f in non_reconnus:
            print(f"   - {f}")
    print(f"{'='*50}")


# Point d'entrée du script
if __name__ == "__main__":
    trier_cours(DOSSIER_SOURCE, MATIERES)