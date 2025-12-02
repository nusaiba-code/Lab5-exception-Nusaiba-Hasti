class CsvException(Exception):
    pass

class FichierIntrouvableException(CsvException):
    pass

class LigneInvalideException(CsvException):
    pass

class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    try:
        with open(chemin, "r", encoding="utf-8") as f:
            lignes = f.readlines()
    except FileNotFoundError:
        raise FichierIntrouvableException(f"Fichier introuvable : {chemin}")

    articles = []

    for ligne in lignes:
        ligne = ligne.strip()
        if not ligne:
            continue  # ignorer les lignes vides

        cols = ligne.split(";")
        if len(cols) != 3:
            raise LigneInvalideException(f"Ligne invalide : {ligne}")

        id_, nom, prix = cols

        # vérifier prix
        try:
            prix = float(prix)
        except ValueError:
            raise LigneInvalideException(f"Prix non numérique : {prix}")

        if prix < 0:
            raise PrixNegatifException(f"Prix négatif détecté : {prix}")

        articles.append({
            "id": id_,
            "nom": nom,
            "prix": prix
        })

    return articles
