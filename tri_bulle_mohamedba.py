# =========================================================
# PROGRAMME : TRI À BULLES SUR UNE MATRICE 2D
# OBJECTIF : Permettre à l'utilisateur de saisir une matrice,
# la trier (croissant ou décroissant) et l'afficher triée.
# =========================================================


# =========================================================
# FONCTION : Création et saisie de la matrice
# =========================================================
def creer_matrice(lignes, colonnes):
    """
    Cette fonction permet à l'utilisateur de remplir une matrice 2D.

    Fonctionnement :
    - On crée une liste vide appelée matrice
    - On parcourt chaque ligne
    - Pour chaque ligne, on crée une liste (ligne)
    - On demande à l'utilisateur de saisir chaque valeur
    - On ajoute chaque valeur dans la ligne
    - Puis on ajoute la ligne complète dans la matrice

    Résultat : une matrice 2D remplie par l'utilisateur
    """

    matrice = []

    for i in range(lignes):
        ligne = []

        for j in range(colonnes):
            valeur = int(input(f"Entrer la valeur de la case [{i}][{j}] : "))
            ligne.append(valeur)

        matrice.append(ligne)

    return matrice


# =========================================================
# FONCTION : Transformer la matrice 2D en liste 1D
# =========================================================
def aplatir_matrice(matrice):
    """
    Cette fonction transforme une matrice 2D en liste 1D.

    Pourquoi ?
    - Le tri à bulles fonctionne plus facilement sur une liste simple
    - Donc on "aplatit" la matrice

    Fonctionnement :
    - On crée une liste vide
    - On parcourt chaque ligne de la matrice
    - Puis chaque élément de la ligne
    - On ajoute chaque élément dans la liste 1D
    """

    tableau = []

    for ligne in matrice:
        for valeur in ligne:
            tableau.append(valeur)

    return tableau


# =========================================================
# FONCTION : Tri à bulles
# =========================================================
def tri_a_bulles(tableau, ordre):
    """
    Cette fonction trie une liste en utilisant l'algorithme du tri à bulles.

    Principe du tri à bulles :
    - On compare deux éléments voisins
    - Si ils ne sont pas dans le bon ordre, on les échange
    - À chaque passage, le plus grand (ou plus petit) élément se place à la fin
    - On répète jusqu'à ce que toute la liste soit triée

    Paramètre ordre :
    - "croissant" : tri du plus petit au plus grand
    - "decroissant" : tri du plus grand au plus petit
    """

    n = len(tableau)

    # Boucle externe : nombre de passages dans la liste
    for i in range(n - 1):

        # Boucle interne : comparaison des éléments voisins
        # On réduit la zone de parcours car la fin est déjà triée
        for j in range(n - i - 1):

            # Cas du tri croissant
            if ordre == "croissant":
                if tableau[j] > tableau[j + 1]:
                    # échange des deux éléments
                    temp = tableau[j]
                    tableau[j] = tableau[j + 1]
                    tableau[j + 1] = temp

            # Cas du tri décroissant
            elif ordre == "decroissant":
                if tableau[j] < tableau[j + 1]:
                    # échange des deux éléments
                    temp = tableau[j]
                    tableau[j] = tableau[j + 1]
                    tableau[j + 1] = temp

    return tableau


# =========================================================
# FONCTION : Reconstruction de la matrice 2D
# =========================================================
def reconstruire_matrice(tableau, lignes, colonnes):
    """
    Cette fonction transforme une liste 1D triée en matrice 2D.

    Fonctionnement :
    - On parcourt la liste triée
    - On remplit une nouvelle matrice ligne par ligne
    - On utilise un index pour suivre la position dans la liste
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


# =========================================================
# PROGRAMME PRINCIPAL
# =========================================================

# Saisie des dimensions de la matrice
lignes = int(input("Entrer le nombre de lignes : "))
colonnes = int(input("Entrer le nombre de colonnes : "))

# Choix du type de tri
ordre = input("Choisir le type de tri (croissant / decroissant) : ").lower()

# Création de la matrice
print("\nSaisie de la matrice :")
matrice = creer_matrice(lignes, colonnes)

# Affichage de la matrice initiale
print("\nMatrice initiale :")
for ligne in matrice:
    print(ligne)

# Transformation en liste 1D
tableau = aplatir_matrice(matrice)

# Tri de la liste
tableau_trie = tri_a_bulles(tableau, ordre)

# Reconstruction en matrice 2D
matrice_triee = reconstruire_matrice(tableau_trie, lignes, colonnes)

# Affichage du résultat final
print("\nMatrice triée :", ordre)
for ligne in matrice_triee:
    print(ligne)