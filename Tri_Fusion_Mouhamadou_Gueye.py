import random

# ─────────────────────────────────────────────
#      Fusion de deux sous-listes triées
# ─────────────────────────────────────────────

def merge(left, right):
    result = []  # Liste qui contiendra le résultat final trié
    i = j = 0    # i parcourt la liste left, j parcourt la liste right

    # On compare les éléments des deux listes tant qu'on n'a pas atteint
    # la fin de l'une des deux listes
    while i < len(left) and j < len(right):
        # Si l'élément courant de left est plus petit ou égal à celui de right
        if left[i] <= right[j]:
            result.append(left[i])  # On ajoute cet élément dans la liste résultat
            i += 1  # On avance dans la liste left
        else:
            # Sinon on prend l'élément de right
            result.append(right[j])
            j += 1  # On avance dans la liste right

    # À ce stade, une des deux listes est terminée
    # On ajoute directement les éléments restants de left (s'il y en a)
    result.extend(left[i:])

    # On ajoute directement les éléments restants de right (s'il y en a)
    result.extend(right[j:])

    # On retourne la liste fusionnée et triée
    return result


# ─────────────────────────────────────────────
#         Tri par fusion (récursif)
# ─────────────────────────────────────────────

def merge_sort(arr):
    # Cas de base : si la liste contient 0 ou 1 élément,
    # elle est déjà triée → on la retourne
    if len(arr) <= 1:
        return arr[:]  # On retourne une copie pour éviter de modifier l'original

    # On calcule le milieu de la liste pour la diviser en deux parties
    mid = len(arr) // 2

    # On applique récursivement le tri sur les deux moitiés :
    # - arr[:mid] : partie gauche
    # - arr[mid:] : partie droite
    # Ensuite on fusionne les deux listes triées avec merge()
    return merge(
        merge_sort(arr[:mid]),   # Tri récursif de la partie gauche
        merge_sort(arr[mid:])    # Tri récursif de la partie droite
    )


# ─────────────────────────────────────────────
#  Tri global d'un tableau 2D
# ─────────────────────────────────────────────

def merge_sort_2d(matrix):
    rows = len(matrix)       # Nombre de lignes du tableau
    cols = len(matrix[0])    # Nombre de colonnes (suppose que toutes les lignes sont de même taille)

    # 1. Aplatir le tableau 2D en une liste 1D
    # On parcourt chaque ligne puis chaque élément de la ligne
    # Exemple : [[1,2],[3,4]] → [1,2,3,4]
    flat = [elem for row in matrix for elem in row]

    # 2. Trier la liste obtenue avec le tri par fusion
    sorted_flat = merge_sort(flat)

    # 3. Reformer le tableau 2D
    # On découpe la liste triée en sous-listes de taille "cols"
    # r représente l'indice de la ligne
    # r * cols → début de la ligne
    # (r + 1) * cols → fin de la ligne
    return [sorted_flat[r * cols:(r + 1) * cols] for r in range(rows)]


# ─────────────────────────────────────────────
#  Génération aléatoire et affichage
# ─────────────────────────────────────────────

def print_matrix(title, m):
    # Affiche une séparation visuelle
    print(f"\n{'─' * 40}")
    # Affiche le titre du tableau
    print(f"  {title}")
    print(f"{'─' * 40}")

    # Parcourt chaque ligne du tableau et l'affiche
    for row in m:
        print("  ", row)


# Définition du nombre de lignes et colonnes
ROWS, COLS = 4, 5

# Génération d'un tableau 2D :
# - boucle externe → crée les lignes
# - boucle interne → remplit chaque ligne avec des nombres aléatoires entre 1 et 99
matrix = [[random.randint(1, 99) for _ in range(COLS)] for _ in range(ROWS)]

# Affichage du tableau initial (non trié)
print_matrix("Tableau original", matrix)

# Tri du tableau avec merge_sort_2d puis affichage du résultat
print_matrix("Tableau trié (tri par fusion)", merge_sort_2d(matrix))