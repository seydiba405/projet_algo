def tri_a_bulles(tab):
    n = len(tab)  # taille du tableau

    for i in range(n - 1):  # boucle externe (nombre de passages)
        for j in range(n - i - 1):  # boucle interne (comparaisons)
            
            # comparer deux éléments adjacents
            if tab[j] > tab[j + 1]:
                # échanger si pas dans le bon ordre
                tab[j], tab[j + 1] = tab[j + 1], tab[j]

    return tab


# Exemple d'utilisation
tableau = [5, 3, 8, 4]
resultat = tri_a_bulles(tableau)
print(resultat)