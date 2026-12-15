import csv
import logging
import os

logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class CsvException(Exception):
    pass


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    articles = []

    if not os.path.isfile(chemin):
        raise FichierIntrouvableException(
            f"Fichier introuvable : {chemin}"
        )

    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            lecteur = csv.reader(fichier, delimiter=";")

            for numero, ligne in enumerate(lecteur, start=1):
                if not ligne or all(not colonne.strip() for colonne in ligne):
                    continue

                if len(ligne) != 3:
                    raise LigneInvalideException(
                        f"Ligne {numero} : 3 colonnes attendues."
                    )

                identifiant, nom, prix = [col.strip() for col in ligne]

                if not identifiant or not nom or not prix:
                    raise LigneInvalideException(
                        f"Ligne {numero} : colonne vide."
                    )

                try:
                    prix = float(prix)
                except ValueError:
                    raise LigneInvalideException(
                        f"Ligne {numero} : prix non numérique."
                    )

                if prix <= 0:
                    raise PrixNegatifException(
                        f"Ligne {numero} : le prix doit être positif."
                    )

                articles.append({
                    "id": identifiant,
                    "nom": nom,
                    "prix": prix
                })

    except UnicodeDecodeError as e:
        raise LigneInvalideException("Encodage du fichier invalide.") from e

    except CsvException as e:
        logging.error(str(e))
        raise

    return articles