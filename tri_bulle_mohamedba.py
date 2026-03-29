import random

# ============================
#  Création d'une matrice 2D aléatoire
# ============================
def creer_matrice(lignes, colonnes, min_val=1, max_val=100):
    """
    Génère une matrice 2D avec des valeurs aléatoires.
    """
    matrice = []
    
    for i in range(lignes):
        ligne = []
        for j in range(colonnes):
            # On remplit chaque case avec une valeur aléatoire
            ligne.append(random.randint(min_val, max_val))
        matrice.append(ligne)
    
    return matrice


# ============================
#  Conversion 2D → 1D
# ============================
def aplatir_matrice(matrice):
    """
    Transforme une matrice 2D en liste 1D pour faciliter le tri.
    """
    tableau = []
    
    for ligne in matrice:
        for element in ligne:
            tableau.append(element)
    
    return tableau


# ============================
#  Conversion 1D → 2D
# ============================
def reconstruire_matrice(tableau, lignes, colonnes):
    """
    Reconstruit une matrice 2D à partir d'une liste triée.
    """
    matrice = []
    index = 0

    for i in range(lignes):
        ligne = []
        for j in range(colonnes):
            ligne.append(tableau[index])
            index += 1
        matrice.append(ligne)
    
    return matrice


# ============================
#  TRI À BULLES (Bubble Sort)
# ============================
def tri_a_bulles(tableau):
    """
    Algorithme de tri à bulles sur une liste 1D.

    Principe :
    - On compare les éléments voisins
    - On échange s'ils sont dans le mauvais ordre
    - À chaque passage, le plus grand élément "remonte" à la fin
    """

    n = len(tableau)

    #  Boucle externe : nombre de passages
    for i in range(n - 1):

        #  On parcourt seulement la partie non triée
        for j in range(n - i - 1):

            #  Comparaison des éléments adjacents
            if tableau[j] > tableau[j + 1]:

                #  Échange des valeurs si mauvais ordre
                tableau[j], tableau[j + 1] = tableau[j + 1], tableau[j]

    return tableau


# ============================
#  PROGRAMME PRINCIPAL
# ============================
if __name__ == "__main__":

    #  Création d'une matrice 2D aléatoire
    lignes = 3
    colonnes = 4
    matrice = creer_matrice(lignes, colonnes)

    print(" Matrice initiale :")
    for ligne in matrice:
        print(ligne)

    #  Étape 1 : conversion 2D → 1D
    tableau = aplatir_matrice(matrice)

    #  Étape 2 : tri à bulles
    tableau_trie = tri_a_bulles(tableau)

    #  Étape 3 : reconstruction 1D → 2D
    matrice_triee = reconstruire_matrice(tableau_trie, lignes, colonnes)

    print("\n Matrice triee :")
    for ligne in matrice_triee:
        print(ligne)