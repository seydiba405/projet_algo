import random

# ─────────────────────────────────────────────
#  Fusion de deux sous-listes triées
# ─────────────────────────────────────────────

def merge(left, right):
    result = []  # Liste résultat triée
    i = j = 0    # Indices pour parcourir left et right

    # Comparer les éléments des deux listes
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])  # Ajouter le plus petit élément
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Ajouter les éléments restants
    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ─────────────────────────────────────────────
#  Tri par fusion (récursif)
# ─────────────────────────────────────────────

def merge_sort(arr):
    # Cas de base : liste déjà triée
    if len(arr) <= 1:
        return arr[:]

    # Division de la liste en deux parties
    mid = len(arr) // 2

    # Tri récursif puis fusion
    return merge(
        merge_sort(arr[:mid]),
        merge_sort(arr[mid:])
    )


# ─────────────────────────────────────────────
#  Tri global d'un tableau 2D
# ─────────────────────────────────────────────

def merge_sort_2d(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    # 1. Transformation du tableau 2D en liste 1D
    flat = [elem for row in matrix for elem in row]

    # 2. Tri avec le tri par fusion
    sorted_flat = merge_sort(flat)

    # 3. Reconstruction du tableau 2D trié
    return [sorted_flat[r * cols:(r + 1) * cols] for r in range(rows)]


# ─────────────────────────────────────────────
#  Recherche dichotomique (binary search)
# ─────────────────────────────────────────────

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    # Tant que la zone de recherche est valide
    while left <= right:
        mid = (left + right) // 2  # Milieu de la liste

        if arr[mid] == target:
            return mid  # Élément trouvé

        elif arr[mid] < target:
            left = mid + 1  # Chercher à droite

        else:
            right = mid - 1  # Chercher à gauche

    return -1  # Non trouvé


# ─────────────────────────────────────────────
#  Recherche dans un tableau 2D trié
# ─────────────────────────────────────────────

def search_2d(matrix, target):
    rows = len(matrix)
    cols = len(matrix[0])

    # 1. Transformation du tableau 2D en 1D
    flat = [elem for row in matrix for elem in row]

    # 2. Recherche dichotomique
    index = binary_search(flat, target)

    # 3. Conversion de l'indice en position 2D (base 1)
    if index != -1:
        # index // cols → ligne (base 0)
        # +1 → pour commencer à 1
        row = (index // cols) + 1

        # index % cols → colonne (base 0)
        # +1 → pour commencer à 1
        col = (index % cols) + 1

        return (row, col)

    return None  # Élément non trouvé


# ─────────────────────────────────────────────
#  Affichage du tableau
# ─────────────────────────────────────────────

def print_matrix(title, m):
    print(f"\n{'─' * 40}")
    print(f"  {title}")
    print(f"{'─' * 40}")
    for row in m:
        print("  ", row)


# ─────────────────────────────────────────────
#  Programme principal
# ─────────────────────────────────────────────

ROWS, COLS = 4, 5

# Génération d'un tableau 2D aléatoire
matrix = [[random.randint(1, 99) for _ in range(COLS)] for _ in range(ROWS)]

# Tri du tableau
sorted_matrix = merge_sort_2d(matrix)

# Affichage
print_matrix("Tableau original", matrix)
print_matrix("Tableau trié (tri par fusion)", sorted_matrix)

# ─────────────────────────────────────────────
#  Saisie utilisateur
# ─────────────────────────────────────────────

# Demander à l'utilisateur le nombre à rechercher
target = int(input("\nEntrez le nombre à rechercher : "))

# ─────────────────────────────────────────────
#  Recherche
# ─────────────────────────────────────────────

position = search_2d(sorted_matrix, target)

# ─────────────────────────────────────────────
#  Résultat
# ─────────────────────────────────────────────

if position:
    print(f"Élément trouvé à la position (ligne, colonne) : {position}")
else:
    print("Élément non trouvé dans le tableau")