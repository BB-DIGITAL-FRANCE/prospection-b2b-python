"""Compter des établissements à vérifier à partir de groupes anonymisés."""
import csv
from pathlib import Path


def bilan(fichier):
    total = sans_url = a_verifier = 0
    with fichier.open(encoding="utf-8-sig", newline="") as source:
        for numero, ligne in enumerate(csv.DictReader(source), start=2):
            n = int(ligne["effectif"])
            site = ligne["site_renseigne"]
            avis = ligne["seuil_avis_atteint"]
            if n < 0 or site not in ("0", "1") or avis not in ("0", "1"):
                raise ValueError(f"Groupe invalide à la ligne {numero}")
            total += n
            if site == "0":
                sans_url += n
                if avis == "1":
                    a_verifier += n
    return total, sans_url, a_verifier


if __name__ == "__main__":
    total, sans_url, a_verifier = bilan(Path(__file__).with_name("synthese.csv"))
    print(f"{total} établissements · {sans_url} sans URL renseignée · {a_verifier} à vérifier en priorité")
