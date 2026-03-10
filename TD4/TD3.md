# TD3 - Manipulation de tableaux avec NumPy

## Exercice 1 : Découverte de NumPy

### Question 1
Importez la bibliothèque NumPy avec l'alias `np`.

### Question 2
Affichez la version de NumPy installée sur votre système.

### Question 3
Créez un vecteur contenant tous les entiers de 5 à 38 inclus. Affichez ce vecteur.

### Question 4
Créez une matrice 3x3 contenant des valeurs entières aléatoires comprises entre 0 et 9 inclus. Affichez cette matrice.

### Question 5
Soit le tableau suivant : `[1, 2, 0, 0, 4, 0]`

Trouvez et affichez les indices des éléments non nuls de ce tableau.

### Question 6
Créez une matrice 10x10 avec des valeurs aléatoires (nombres flottants).

Trouvez et affichez les valeurs minimale et maximale de cette matrice.

### Question 7
Créez un vecteur aléatoire de taille 10.

Affichez ce vecteur, puis remplacez sa valeur maximale par 0. Affichez le vecteur modifié.

### Question 8
Créez une matrice 2x2 avec des entiers aléatoires entre 1 et 9.

Pour chaque ligne de cette matrice :
- Calculez la moyenne de la ligne
- Soustrayez cette moyenne à tous les éléments de la ligne (centrage)

Affichez la matrice originale, les moyennes de chaque ligne, et la matrice centrée.

### Question 9
Créez une matrice aléatoire de taille 5x4 avec des entiers entre 1 et 99.

Demandez à l'utilisateur d'entrer un numéro de colonne (entre 0 et 3).

Triez la matrice selon les valeurs de cette colonne (ordre croissant) et affichez le résultat.

**Indice** : Utilisez `np.argsort()` pour obtenir les indices qui trieraient la colonne, puis utilisez ces indices pour réorganiser les lignes de la matrice.
