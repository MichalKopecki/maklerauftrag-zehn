# Programm berechnet die Flächen mehrerer Räume
# Leere liste erstellen
raume = []

print("=== Raumflächen-Rechner ===")

# Läuft so lange nicht beendet
while True:
    # Raumbezeichung wird eingegeben
    name = input("Raumbezeichung eingeben oder ENTER zu beenden: ").strip()

    # Wenn wird nichts eingegeben und Enter gedrückt schleife wird beendet
    if not name:
        break

    # Länge und breite werden eingegeben
    laenge = float(input(f"Länge von '{name}': "))
    breite = float(input(f"Breite von '{name}': "))

    # Fläche wird berechnet
    flaeche = laenge * breite

    # Raum als Dictionary wird in Liste gespeichert
    raume.append({"name": name, "flaeche": flaeche})
    print(f" -> Fläche:{flaeche:.2f} qm")

# Falls keine Raume eingetragen wurden
if not raume:
    print("Keine Raume eingegeben.")
else:
    print("=== Übersicht ===")

    # Berechnete fläche wird ausgegeben (formatierung hinzufügen)
    for t in raume:
        print(f"{t['name']:<20} {t['flaeche']:>8.2f} qm")

    # Gesamtfläche wird berechnet
    gesamt = sum(t["flaeche"] for t in raume)
    print("==========================")

    # Gesamtfläche wird ausgegeben
    print(f"  {'Gesamtfläche':<20} {gesamt:>} qm")