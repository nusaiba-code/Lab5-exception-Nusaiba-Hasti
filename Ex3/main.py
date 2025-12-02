from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

def main():
    chemin = "tests/valid.csv"

    try:
        articles = charger_csv(chemin)
        print("Import réussi !")
        for a in articles:
            print(a)

    except FichierIntrouvableException as e:
        print("Erreur :", e)

    except LigneInvalideException as e:
        print("Erreur :", e)

    except PrixNegatifException as e:
        print("Erreur :", e)

if __name__ == "__main__":
    main()

