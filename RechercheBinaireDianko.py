#pour la recherche binaire le tableau doit être déjà trié 
#tri tableau 
#tableau entiers a deux dimensions
print("***Ce programme permet de rechercher un élément dans tableau de nombres.***\n ")
print("Veuillez renseigner le nombre de lignes et le nombre de colonnes du tableau!\n")
line=input("ligne:")
column=input("colonne:")
#python recupere les input en chaine de caractères ici on a besoin des valeurs entieres pour verifier 
#que le user ne mette pas de nombres de lignes ou de colonnes négatives
# donc on fait un cast (reconversion forcée) en int 
line=int (line)
column=int (column)
while line<=0 or column<=0:
    print("Veuillez renseigner le nombre de lignes et de colonnes")
    line=input("ligne:")
    column=input("colonne:")
    line=int(line)
    column=int(column)

tab=[[0 for _ in range(column)] for _ in range(line)] #un tableau rempli de 0
for i in range(line):
    for j in range(column):
        print(f"Ligne{i+1} colonne{j+1}")
        tab[i][j]=input("nombre:")
        tab[i][j]=float(tab[i][j])
print("Tableau ")
for i in range (line):
    affichage_ligne= "|"
    for j in range (column):
        #print("**Tableau avant tri**")
        n=tab[i][j]
        n=float(n)
        affichage_ligne +=f"{n:^5} |"
    print(affichage_ligne)

#tri
# On parcourt chaque case du tableau (i, j)
for i1 in range(line):
    for j1 in range(column):
        
        # On suppose que la case actuelle est le minimum
        i_min, j_min = i1, j1
        
        # On cherche un plus petit dans TOUT le reste du tableau
        for i2 in range(i1, line):
            # Si on est sur la même ligne que i1, on commence à j1 + 1
            debut_j = j1 + 1 if i2 == i1 else 0
            for j2 in range(debut_j, column):
                
                # Tri Ordre croissant
                
                    if tab[i2][j2] < tab[i_min][j_min]:
                        i_min, j_min = i2, j2
                    """# Décroissant
                    if tab[i2][j2] > tab[i_min][j_min]:
                        i_min, j_min = i2, j2"""

        # On échange la valeur de la case actuelle (i1, j1) avec le min trouvé
        tab[i1][j1], tab[i_min][j_min] = tab[i_min][j_min], tab[i1][j1]
print("tableau après tri")
for i in range (line):
    affichage_ligne= "|"
    for j in range (column):
        #print("**Tableau avant tri**")
        n=tab[i][j]
        affichage_ligne +=f"{n:^5} |"
    print(affichage_ligne)
print("Quel élément souhaitez-vous rechercher ?")
search=input("élément:")
search=float(search)
# On simule un tableau à une seule dimension pour la recherche binaire
bas = 0
haut = (line * column) - 1
trouve = False

while bas <= haut:
    # 1. On trouve le milieu "virtuel" en 1D (division entière obligatoire //)
    milieu_1d = (bas + haut) // 2
    
    # 2. On convertit ce milieu 1D en coordonnées 2D (ligne et colonne)
    midL = milieu_1d // column
    midC = milieu_1d % column
    
    valeur_milieu = tab[midL][midC]
    
    # 3. On applique la logique de la recherche binaire
    if valeur_milieu == search:
        print(f"Elément trouvé à la ligne {midL} colonne {midC}")
        trouve = True
        break # On arrête la boucle, on a trouvé !
    elif valeur_milieu < search:
        bas = milieu_1d + 1  # L'élément est plus grand, on cherche à droite
    else:
        haut = milieu_1d - 1 # L'élément est plus petit, on cherche à gauche

if not trouve:
    print("Élément non présent dans le tableau.")

print("Bye!")
