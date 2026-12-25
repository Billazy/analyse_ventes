
"""Analyse des ventes 2024 - projet data équipe."""

import csv
import pandas as pd


def charger_ventes(chemin):
    with open(chemin, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def ca_total(ventes):
    return sum(float(v["montant"]) for v in ventes)


def ca_par_region(ventes):
    df = pd.DataFrame(ventes)

    df["montant"] = pd.to_numeric(df["montant"])

    agg = df.groupby("region")["montant"].sum()

    return agg


# Analyse des ventes résumée
if __name__ == "__main__":

    ventes = charger_ventes("data/ventes_2024.csv")

    print(f"Nombre de ventes : {len(ventes)}")
    print(f"Chiffre d'affaires total : {ca_total(ventes):.2f} EUR")
    print(f"Chiffre d'affaires par région :\n{ca_par_region(ventes)}")
