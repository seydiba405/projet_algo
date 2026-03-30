"""
Module : recherche_lineaire.py
==============================
Module Python pour la recherche linéaire dans une table à deux dimensions.

Utilisation :
    import recherche_lineaire
    table = recherche_lineaire.generer_table(3, 4)
    resultats = recherche_lineaire.recherche_lineaire_2d(table, valeur)
"""

import random


def generer_table(lignes: int, colonnes: int, min_val: int = 0, max_val: int = 100) -> list:
    """
    Génère une table à deux dimensions remplie de valeurs aléatoires.

    Paramètres :
        lignes   : nombre de lignes
        colonnes : nombre de colonnes
        min_val  : valeur minimale (incluse)
        max_val  : valeur maximale (incluse)

    Retourne :
        Une liste de listes d'entiers aléatoires.
    """
    return [
        [random.randint(min_val, max_val) for _ in range(colonnes)]
        for _ in range(lignes)
    ]


def recherche_lineaire_2d(table: list, cible) -> list:
    """
    RECHERCHE LINÉAIRE dans une table à deux dimensions.
    -----------------------------------------------------
    Principe :
      La recherche linéaire (ou séquentielle) parcourt chaque élément
      de la table un par un, ligne par ligne, colonne par colonne,
      jusqu'à avoir tout parcouru.

      Pour chaque case, on compare simplement la valeur avec la cible.
      Si elles sont égales, on enregistre la position (ligne, colonne).

      Aucun tri préalable n'est nécessaire — c'est l'avantage principal
      de cet algorithme.

    Complexité :
      - Pire cas  : O(n*m) — valeur absente, on parcourt toute la table
      - Meilleur  : O(1)   — valeur en première position
      - Espace    : O(1)

    Paramètres :
        table  : la table 2D (liste de listes)
        cible  : la valeur à rechercher

    Retourne :
        Une liste de tuples (ligne, colonne) pour toutes les occurrences
        trouvées. Retourne une liste vide [] si la valeur est absente.

    Exemple :
        >>> table = [[45, 12], [67, 45]]
        >>> recherche_lineaire_2d(table, 45)
        [(0, 0), (1, 1)]
    """
    positions = []  # Contiendra toutes les positions trouvées

    for i, ligne in enumerate(table):          # Parcours ligne par ligne
        for j, valeur in enumerate(ligne):     # Parcours colonne par colonne
            if valeur == cible:
                # Valeur trouvée → on enregistre la position (i, j)
                positions.append((i, j))
            # On continue même après une trouvaille pour trouver TOUS les doublons

    return positions  # Liste vide si jamais trouvé


# ===========================================================================
# DÉMONSTRATION
# ===========================================================================

if __name__ == "__main__":

    random.seed(42)

    # Génération d'une table aléatoire 3×5
    table = generer_table(3, 5, 1, 50)

    print("Table générée aléatoirement :")
    for ligne in table:
        print(" ", ligne)

    # On cherche une valeur présente et une absente
    valeur_presente = table[1][2]
    valeur_absente  = 999

    print(f"\nRecherche de '{valeur_presente}' (valeur existante) :")
    res = recherche_lineaire_2d(table, valeur_presente)
    print(f"  → Trouvé à : {res}")

    print(f"\nRecherche de '{valeur_absente}' (valeur absente) :")
    res = recherche_lineaire_2d(table, valeur_absente)
    print(f"  → {res if res else 'Non trouvé'}")
