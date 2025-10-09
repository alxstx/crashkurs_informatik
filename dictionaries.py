
boxes = {
    "books": "Faust",
    "clothes": "Hemd",
    "food": "Pizza"
}
# Ein Dictionary speichert Daten als Schlüssel-Wert-Paare
#                                    Key-value pairs


print(f"{boxes["books"]}\n")
# Zugriff auf Werte über ihren Schlüssel

boxes["electronics"] = "Laptop"
# Einen neuen Schlüssel hinzufügen

boxes["clothes"] = "Hosen"
# Einen bestehenden Wert ändern

for box in boxes:
    print(box)
# Alle keys printen

del boxes["electronics"]
# Einen Eintrag entfernen

print(f"\n{boxes}")