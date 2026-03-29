"""
Tri Rapide (Quicksort) — Implémentation en Python
"""

import random


# ─────────────────────────────────
# 1. VERSION FONCTIONNELLE
# ─────────────────────────────────

def quicksort(arr):
    """
    Tri rapide fonctionnel (non en place).
    Complexité : O(n log n) en moyenne, O(n²) au pire cas.
    Mémoire    : O(n)
    """
    if len(arr) <= 1:
        return arr

    pivot  = arr[len(arr) // 2]
    gauche = [x for x in arr if x < pivot]
    milieu = [x for x in arr if x == pivot]
    droite = [x for x in arr if x > pivot]

    return quicksort(gauche) + milieu + quicksort(droite)


# ─────────────────────────────────
# 2. VERSION EN PLACE
# ─────────────────────────────────

def quicksort_en_place(arr, bas=0, haut=None):
    """
    Tri rapide en place (modifie la liste directement).
    Complexité : O(n log n) en moyenne.
    Mémoire    : O(log n)
    """
    if haut is None:
        haut = len(arr) - 1

    if bas < haut:
        idx_pivot = _partition(arr, bas, haut)
        quicksort_en_place(arr, bas, idx_pivot - 1)
        quicksort_en_place(arr, idx_pivot + 1, haut)


def _partition(arr, bas, haut):
    pivot = arr[haut]
    i = bas - 1

    for j in range(bas, haut):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[haut] = arr[haut], arr[i + 1]
    return i + 1


# ─────────────────────────────────
# 3. VERSION PIVOT ALÉATOIRE
# ─────────────────────────────────

def quicksort_aleatoire(arr, bas=0, haut=None):
    """
    Tri rapide avec pivot aléatoire.
    Évite le pire cas O(n²) sur les listes déjà triées.
    """
    if haut is None:
        haut = len(arr) - 1

    if bas < haut:
        idx_aleatoire = random.randint(bas, haut)
        arr[idx_aleatoire], arr[haut] = arr[haut], arr[idx_aleatoire]

        idx_pivot = _partition(arr, bas, haut)
        quicksort_aleatoire(arr, bas, idx_pivot - 1)
        quicksort_aleatoire(arr, idx_pivot + 1, haut)


# ─────────────────────────────────
# 4. VERSION ITÉRATIVE
# ─────────────────────────────────

def quicksort_iteratif(arr):
    """
    Tri rapide itératif (pile explicite).
    Évite les RecursionError sur de très grandes listes.
    """
    if len(arr) <= 1:
        return

    pile = [(0, len(arr) - 1)]

    while pile:
        bas, haut = pile.pop()
        if bas < haut:
            idx_pivot = _partition(arr, bas, haut)
            pile.append((bas, idx_pivot - 1))
            pile.append((idx_pivot + 1, haut))


# ─────────────────────────────────
# EXEMPLE D'UTILISATION
# ─────────────────────────────────

if __name__ == "__main__":
    data = [64, 25, 12, 22, 11, 90, 3, 47]

    print("Original          :", data)
    print("Fonctionnel       :", quicksort(data))

    a = data[:]
    quicksort_en_place(a)
    print("En place          :", a)

    b = data[:]
    quicksort_aleatoire(b)
    print("Pivot aléatoire   :", b)

    c = data[:]
    quicksort_iteratif(c)
    print("Itératif          :", c)
