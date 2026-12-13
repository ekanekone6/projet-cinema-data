import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/films_data.csv").drop_duplicates().reset_index(drop=True)
df["duree_min"] = df["duree_min"].fillna(df["duree_min"].median())
df["note"] = df["note"].fillna(df["note"].median())
df["recettes_m"] = df["recettes_m"].fillna(
    df.groupby("genre")["recettes_m"].transform("median")
)
df["ratio_recettes_budget"] = df["recettes_m"] / df["budget_m"]

stats = (
    df.groupby("genre")["ratio_recettes_budget"]
    .mean()
    .sort_values(ascending=True)
)

plt.figure(figsize=(7.5, 4.5))
barres = plt.barh(stats.index, stats.values, color="#3498db", height=0.55)
plt.xlim(0, stats.max() * 1.18)
plt.xlabel("Ratio moyen (Recettes / Budget)")
plt.title("Rentabilité relative par genre cinématographique")

for barre in barres:
    largeur = barre.get_width()
    plt.text(largeur + 0.08, barre.get_y() + barre.get_height() / 2, f"{largeur:.2f}x", va="center", fontweight="bold")

plt.tight_layout()
plt.savefig("ratio_par_genre.png", dpi=150)
print("Graphique enregistré sous ratio_par_genre.png !")