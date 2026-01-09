class DigiBib:
    def __init__(self, titel, autor, erscheinungsjahr, status):
        self.titel = titel
        self.autor = autor
        self.erscheinungsjahr = erscheinungsjahr
        self.status = status

Bib = [
        DigiBib("Von dieser Welt", "James Baldwin", 1953, "verfügbar"),
        DigiBib("1984", "George Orwell", 1949, "ausgeliehen"),
        DigiBib("Der große Gatsby", "F. Scott Fitzgerald", 1925, "verfügbar"),
        DigiBib("Die Verwandlung", "Franz Kafka", 1915, "verfügbar"),
        DigiBib("Faust", "Johann Wolfgang von Goethe", 1808, "verfügbar"),
        DigiBib("Frankenstein", "Mary Shelley", 1818, "ausgeliehen"),
        DigiBib("Harry Potter", "J. K. Rowling", 1997, "ausgeliehen"),
]    

def system():
    print("\033[92m=== Digitale Bibliothek ===\033[0m")
    print("1. Buch hinzufügen")
    print("2. Buch entfernen")
    print("3. Nach Titel suchen")
    print("4. Nach Autor suchen")
    print("5. Verfügbare Bücher anzeigen")
    print("6. Ausgeliehene Bücher anzeigen")
    print("7. Buch ausleihen")
    print("8. Buch zurückgeben")
    print("9. Statistiken anzeigen")
    print("0. Programm beenden")

while True: 
    system()
    eingabe = int(input("\033[91mWähle eine Option: \033[0m"))
    if eingabe == 1:
        Bib.append(DigiBib(input("Titel: "), input("Autor: "), int(input("Erscheinungsjahr: ")), "verfügbar"))
        print("Buch wurde erfolgreich hinzugefügt!")
    elif eingabe == 2:
        Titel = str(input("Titel: "))
        Autor = str(input("Autor: "))
        Erscheinungsjahr = int(input("Erscheinungsjahr: "))
        Verfügbarkeit = str(input("Verfügbarkeit: "))
        i = 0
        for DigiBib in Bib:
            if DigiBib.titel == Titel and DigiBib.autor == Autor and DigiBib.erscheinungsjahr == Erscheinungsjahr and DigiBib.status == Verfügbarkeit:
                Bib.pop(i)
                print("Buch wurde erfolgreich entfernt!")
            i = i + 1
    elif eingabe == 3:
        Titel = str(input("Titel: "))
        print("Verfügbare Bücher von diesem Titel:")
        for DigiBib in Bib:
            if DigiBib.titel == Titel:
                print(f"{DigiBib.titel} von {DigiBib.autor} veröffentlich {DigiBib.erscheinungsjahr}")
    elif eingabe == 4:
        Autor = str(input("Autor: "))
        print("Verfügbare Bücher von diesem Autor:")
        for DigiBib in Bib:
            if DigiBib.autor == Autor:
                print(f"{DigiBib.titel} von {DigiBib.autor} veröffentlich {DigiBib.erscheinungsjahr}")
    elif eingabe == 5:
        print("Verfügbare Bücher:")
        for DigiBib in Bib:
            if DigiBib.status == "verfügbar":
                print(f"{DigiBib.titel} von {DigiBib.autor} veröffentlich {DigiBib.erscheinungsjahr}")
    elif eingabe == 6:
        print("Ausgeliehene Bücher:")
        for DigiBib in Bib:
            if DigiBib.status == "ausgeliehen":
                print(f"{DigiBib.titel} von {DigiBib.autor} veröffentlich {DigiBib.erscheinungsjahr}")
    elif eingabe == 7:
        Titel = str(input("Titel: "))
        Autor = str(input("Autor: "))
        Erscheinungsjahr = int(input("Erscheinungsjahr: "))
        for DigiBib in Bib:
            if DigiBib.titel == Titel and DigiBib.autor == Autor and DigiBib.erscheinungsjahr == Erscheinungsjahr and DigiBib.status == "verfügbar":
                DigiBib.status = "ausgeliehen"
                print("Buch erfolgreich ausgeliehen!")
    elif eingabe == 8:
        Titel = str(input("Titel: "))
        Autor = str(input("Autor: "))
        Erscheinungsjahr = int(input("Erscheinungsjahr: "))
        for DigiBib in Bib:
            if DigiBib.titel == Titel and DigiBib.autor == Autor and DigiBib.erscheinungsjahr == Erscheinungsjahr and DigiBib.status == "ausgeliehen":
                DigiBib.status = "verfügbar"
                print("Buch erfolgreich zurückgegeben!")
    elif eingabe == 9:
        i = 0
        for DigiBib in Bib:
            i = i + 1
        print("Anzahl der Bücher in der Bibliothek: " + str(i))
        j = 0
        for DigiBib in Bib:
            if DigiBib.status == "verfügbar":
                j = j + 1
        print("Anzahl der verfügbaren Bücher in der Bibliothek: " + str(j))
        k = 0
        for DigiBib in Bib:
            if DigiBib.status == "ausgeliehen":
                k = k + 1
        print("Anzahl der ausgeliehenen Bücher in der Bibliothek: " + str(k))
    elif eingabe == 0:
        print("Die Bibliothek schließt!")
        break
