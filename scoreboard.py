import os

while True:
    print("\n--- MENÜ ---")
    print("1 - Neuen Score speichern")
    print("2 - Alle Scores anzeigen")
    print("3 - Highscore anzeigen")
    print("4 - Beenden")

    auswahl = input("Wahl: ")

    if auswahl == "1":

        name = input("Name: ")
        score = input("Score: ")

        file = open("scores.txt", "a")
        file.write(name + "," + score + "\n")
        file.close()

        log = open("log.txt", "a")
        log.write("Neu: " + name + " (" + score + ")\n")
        log.close()

        print("Gespeichert!")

    elif auswahl == "2":

        if os.path.exists("scores.txt"):
            file = open("scores.txt", "r")
            inhalt = file.read()
            print("\nAlle Scores:")
            print(inhalt)
            file.close()
        else:
            print("Noch keine Scores.")

    elif auswahl == "3":
        if os.path.exists("scores.txt"):
            bester_spieler = ""
            bester_score = -1

            file = open("scores.txt", "r")
            for zeile in file:
                teile = zeile.split(",")
                name_datei = teile[0]
                score_datei = int(teile[1])

                if score_datei > bester_score:
                    bester_score = score_datei
                    bester_spieler = name_datei
            file.close()

            print("Highscore: " + bester_spieler + " - " + str(bester_score))

            log = open("log.txt", "a")
            log.write("Highscore abgefragt\n")
            log.close()
        else:
            print("Noch keine Scores.")

    elif auswahl == "4":
        print("Tschüss!")
        break