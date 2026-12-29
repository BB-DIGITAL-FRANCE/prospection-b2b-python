# Qualification B2B avec Python et CSV

![Prospection B2B à l’international](couverture.jpg)

[Portfolio de Bruno Biolzi](https://github.com/BB-DIGITAL-FRANCE) · [Étude de cas complète](https://bb-digital-solutions.web.app/realisations/prospection-b2b-fichiers-csv-multilingues)

## Quelles entreprises examiner en premier ?

Sur un fichier de **500 établissements de plomberie**, 75 lignes ne contiennent aucune adresse de site web. Parmi elles, **37** cumulent une note d’au moins 4,5 sur 5 et au moins 20 avis. Ce sont les premières fiches que je vérifierais pour une agence web.

Une case vide peut aussi signaler une information manquante. Avant de préparer une proposition, je recherche donc le site de l’entreprise et vérifie comment ses clients peuvent demander un devis.

## Reproduire le calcul

Téléchargez [prioriser.py](prioriser.py) et [synthese.csv](synthese.csv) dans le même dossier. Python 3.8 ou supérieur suffit. Le calcul est local et ne nécessite ni clé API ni installation de bibliothèque.

```sh
python prioriser.py
```

```text
500 établissements · 75 sans URL renseignée · 37 à vérifier en priorité
```

Chaque ligne du CSV représente un groupe. Le script additionne la colonne `effectif`. La valeur 1 indique qu’une URL est renseignée ou que les deux seuils d’avis sont atteints, selon la colonne. La priorité du fichier initial est conservée pour comparaison, indépendamment de ce filtre.

## Du périmètre géographique au fichier commercial

![Carte des zones de travail autour de Paris](capture.jpg)

La carte illustre le choix d’un métier, d’une ville et d’un rayon sur un autre cas, les serruriers à Paris. Elle permet de repérer les zones déjà travaillées.

Pour les artisans en France, j’ai organisé le fichier de travail en 49 colonnes. Trois champs guident la préparation commerciale.

| Champ | Question à traiter |
| --- | --- |
| Points forts et axes d’amélioration | Quels éléments inspirent déjà confiance aux clients ? |
| Opportunité commerciale | Quel besoin mérite une vérification ? |
| Angle d’approche | Quelle question poser au premier échange ? |

L’exemple Python est une démonstration autonome sur des données agrégées. Les coordonnées, les identifiants et le moteur de collecte restent privés.

[Voir le CRM](https://github.com/BB-DIGITAL-FRANCE/crm-espace-client) · [Voir l’audit SEO](https://github.com/BB-DIGITAL-FRANCE/audit-seo-firebase)
