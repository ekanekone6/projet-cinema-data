from pathlib import Path
import pandas as pd

dossier_data = Path("data")
dossier_data.mkdir(exist_ok=True)

donnees = [
    {"titre": "Horizon Solaire", "genre": "Sci-Fi", "annee": 2021, "duree_min": 148, "budget_m": 120.0, "recettes_m": 410.5, "note": 8.2},
    {"titre": "Les Ombres de minuit", "genre": "Thriller", "annee": 2020, "duree_min": 118, "budget_m": 25.0, "recettes_m": 94.0, "note": 7.6},
    {"titre": "Rire en cascade", "genre": "Comedie", "annee": 2022, "duree_min": 96, "budget_m": 14.0, "recettes_m": 68.2, "note": 6.8},
    {"titre": "Dernier Rempart", "genre": "Action", "annee": 2019, "duree_min": 134, "budget_m": 150.0, "recettes_m": 520.0, "note": 7.9},
    {"titre": "Échos d'hiver", "genre": "Drame", "annee": 2023, "duree_min": 126, "budget_m": 12.0, "recettes_m": 31.4, "note": 8.5},
    {"titre": "Galaxie Oubliée", "genre": "Sci-Fi", "annee": 2022, "duree_min": 155, "budget_m": 180.0, "recettes_m": 295.0, "note": 7.1},
    {"titre": "Code Rouge 7", "genre": "Action", "annee": 2021, "duree_min": 122, "budget_m": 95.0, "recettes_m": 340.8, "note": 7.4},
    {"titre": "Un Dimanche à Paris", "genre": "Comedie", "annee": 2020, "duree_min": 102, "budget_m": 18.5, "recettes_m": None, "note": 7.2},
    {"titre": "La Chambre Froide", "genre": "Thriller", "annee": 2023, "duree_min": 112, "budget_m": 19.0, "recettes_m": 78.6, "note": None},
    {"titre": "Racines", "genre": "Drame", "annee": 2021, "duree_min": 131, "budget_m": 9.5, "recettes_m": 44.1, "note": 8.4},
    {"titre": "Nébuleuse X", "genre": "Sci-Fi", "annee": 2024, "duree_min": 142, "budget_m": 165.0, "recettes_m": 615.0, "note": 8.0},
    {"titre": "Vitesse Limite", "genre": "Action", "annee": 2020, "duree_min": 115, "budget_m": 80.0, "recettes_m": 210.3, "note": 6.9},
    {"titre": "Coup de Théâtre", "genre": "Comedie", "annee": 2023, "duree_min": None, "budget_m": 15.0, "recettes_m": 59.7, "note": 7.5},
    {"titre": "Le Silence des Cimes", "genre": "Drame", "annee": 2022, "duree_min": 129, "budget_m": 16.0, "recettes_m": 52.8, "note": 8.1},
    {"titre": "Traque Nocturne", "genre": "Thriller", "annee": 2019, "duree_min": 124, "budget_m": 32.0, "recettes_m": 112.4, "note": 7.7},
    {"titre": "Horizon Solaire", "genre": "Sci-Fi", "annee": 2021, "duree_min": 148, "budget_m": 120.0, "recettes_m": 410.5, "note": 8.2},
]

df = pd.DataFrame(donnees)
df.to_csv(dossier_data / "films_data.csv", index=False)
print("Fichier data/films_data.csv créé avec", len(df), "lignes.")