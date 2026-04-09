import json

class Konto:
    def __init__(self, name, kontostand):
        self.__guthaben = 0

    def einzahlen(self, betrag):
        if betrag > 0:
            self.__guthaben += betrag

    def guthaben_anzeigen(self):
        return self.__guthaben

class Bankkonto(Konto):
    def __init__(self, name, kontostand):
        super().__init__(name, kontostand)
        self.name = name
        self.kontostand = kontostand

    def einzahlen(self, betrag):
        self.kontostand += betrag
        print(f"{betrag}€ eingezahlt. Neuer Kontostand lautet {self.kontostand}€")

    def abheben(self, betrag):
        if self.kontostand < betrag:
            print("nicht genug Guthaben!")
        else:
            self.kontostand -= betrag
            print(f"{betrag}€ abgehoben. Neuer Kontostand lautet {self.kontostand}€")

    def anzeigen(self):
        print(f"Kontostand von {self.name} lautet {self.kontostand}€")

def bankkonto_speichern(konto):
    daten = {
        "name": konto.name,
        "kontostand": konto.kontostand
    }
    with open("bankkonto.json", "w") as datei:
        json.dump(daten, datei)

def bankkonto_laden():
    try:
        with open("bankkonto.json", "r") as datei:
            daten = json.load(datei)
            return Bankkonto(daten["name"], daten["kontostand"])  # ← Objekt neu erstellen
    except FileNotFoundError:
        return None

konto1 = bankkonto_laden()
if konto1 is None:
    konto1 = Bankkonto("Pascal", 5000)

while True:
    print("""
    --- Bankkonto ---
    1. Einzahlen
    2. Abheben
    3. Anzeigen
    4. Beenden  
    """)

    auswahl = input("Was möchtest du tun? ")
    if auswahl == "1":
        betrag = int(input("Wie viel € möchtest du einzahlen? "))
        konto1.einzahlen(betrag)
        bankkonto_speichern(konto1)
    elif auswahl == "2":
        betrag = int(input("Wie viel € möchtest du abheben? "))
        konto1.abheben(betrag)
        bankkonto_speichern(konto1)
    elif auswahl == "3":
        konto1.anzeigen()
    elif auswahl == "4":
        break
    else:
        print("ungültige Eingabe!")