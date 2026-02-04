from datetime import datetime
import os

while True:
    print("\n--- Teilnehmerverwaltung ---")
    print("1 - Teilnehmer hinzufügen")
    print("2 - Teilnehmer anzeigen")
    print("3 - Beenden")

    choice = input("Auswahl: ")

    if choice == "1":
        name = input("Name eingeben: ")
        heute = datetime.today()
        with open("teilnehmer.txt", "a", encoding="utf-8") as file:
            file.write(f"{heute} ;{name};anwesend\n")
        print("Teilnehmer wurde gespeichert.")

    elif choice == "2":
        if not os.path.exists("teilnehmer.txt"):
            print("Noch keine Datei vorhanden. Bitte zuerst Teilnehmer hinzufügen.")
        else:
            print("\nTeilnehmerliste:")
            with open("teilnehmer.txt", "r", encoding="utf-8") as file:
                print(file.read())

    elif choice == "3":
        print("Programm beendet.")
        break

    else:
        print("Ungültige Auswahl. Bitte 1, 2 oder 3 eingeben.")