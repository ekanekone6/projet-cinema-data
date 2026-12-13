# Analyse de Données Cinéma & Rentabilité par Genre — Python & Pandas

Projet d'analyse exploratoire de données (EDA) portant sur un jeu de données de films (budgets, recettes, durées, notes et genres). L'objectif est d'illustrer un pipeline complet de nettoyage de données, d'ingénierie de métrique et de visualisation avec `pandas` et `matplotlib`.

## Stack technique
- **Langage :** Python
- **Manipulation & nettoyage :** `pandas` (`drop_duplicates`, `isna`, `fillna`, `groupby`, `agg`)
- **Visualisation :** `matplotlib`

## Démarche et résultats clés
- **Nettoyage des données :** suppression des doublons exacts (passage de 16 à 15 lignes) et traitement des valeurs manquantes (`duree_min`, `note` et `recettes_m`) afin d'obtenir un jeu de données complet.
- **Indicateur métier :** création du ratio **Recettes / Budget** pour comparer l'efficacité financière au-delà du seul volume brut.
- **Comparaison par genre :** la catégorie **Comedie** affiche le meilleur ratio moyen (**4,10x**), devant **Thriller** (**3,80x**), **Drame** (**3,52x**), **Action** (**3,23x**) et **Sci-Fi** (**2,93x**), montrant qu'un budget plus contenu peut offrir un meilleur retour sur investissement relatif.

## Visualisation
![Rentabilité relative par genre cinématographique](ratio_par_genre.png)

## Structure du projet
- `data/films_data.csv` : jeu de données source.
- `generer_donnees.py` : génération du jeu de données initial.
- `analyse_films.py` : nettoyage, création du ratio recettes/budget et statistiques par genre.
- `graphique_genres.py` : génération du graphique `ratio_par_genre.png`.