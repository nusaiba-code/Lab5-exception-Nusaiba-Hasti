from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

print("=== TEST 1 : valid.csv ===")
print(charger_csv("tests/valid.csv"))

print("\n=== TEST 2 : fichier absent ===")
try:
    charger_csv("tests/inexistant.csv")
except FichierIntrouvableException as e:
    print("OK :", e)

print("\n=== TEST 3 : prix texte ===")
try:
    charger_csv("tests/prix_texte.csv")
except LigneInvalideException as e:
    print("OK :", e)

print("\n=== TEST 4 : prix négatif ===")
try:
    charger_csv("tests/prix_negatif.csv")
except PrixNegatifException as e:
    print("OK :", e)
