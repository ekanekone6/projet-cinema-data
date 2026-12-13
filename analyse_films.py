import pandas as pd

# 1. Chargement et aperçu initial
df = pd.read_csv("data/films_data.csv")
print("Nombre de lignes initial :", len(df))
print("\nValeurs manquantes avant nettoyage :")
print(df.isna().sum())

# 2. Suppression des doublons exacts
df = df.drop_duplicates().reset_index(drop=True)
print("\nNombre de lignes après suppression des doublons :", len(df))

# 3. Remplissage propre des valeurs manquantes
# Pour la durée et la note, on utilise la médiane (moins sensible aux extrêmes que la moyenne)
df["duree_min"] = df["duree_min"].fillna(df["duree_min"].median())
df["note"] = df["note"].fillna(df["note"].median())

# Pour les recettes manquantes, on garde la ligne mais on peut remplacer par le ratio moyen du genre ou laisser/imputer proprement
# Ici, on remplit 'recettes_m' par la médiane des recettes du même genre
df["recettes_m"] = df["recettes_m"].fillna(
    df.groupby("genre")["recettes_m"].transform("median")
)

# 4. Création d'une métrique métier : retour sur budget (recettes / budget)
df["ratio_recettes_budget"] = (df["recettes_m"] / df["budget_m"]).round(2)

print("\nValeurs manquantes après nettoyage :")
print(df.isna().sum())

# 5. Analyse exploratoire par genre
stats_genre = (
    df.groupby("genre")
    .agg(
        nb_films=("titre", "count"),
        note_moyenne=("note", "mean"),
        budget_moyen_m=("budget_m", "mean"),
        recettes_moyennes_m=("recettes_m", "mean"),
        ratio_moyen=("ratio_recettes_budget", "mean"),
    )
    .round(2)
    .sort_values(by="ratio_moyen", ascending=False)
)

print("\nStatistiques par genre (triées par ratio recettes / budget) :")
print(stats_genre)