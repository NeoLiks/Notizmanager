import json
import os
from cryptography.fernet import Fernet


class EncryptedNoteManager:
    def __init__(self, datei="notizen.json", key_file="key.key"):
        self.datei = datei
        self.key_file = key_file
        self.fernet = self.lade_schluessel()

    def lade_schluessel(self):
        # Lädt oder erzeugt einen Schlüssel.
        if not os.path.exists(self.key_file):
            key = Fernet.generate_key()
            with open(self.key_file, "wb") as f:
                f.write(key)
        else:
            with open(self.key_file, "rb") as f:
                key = f.read()
        return Fernet(key)

    def lade_notizen(self):
        # Lädt notizen
        if not os.path.exists(self.datei):
            return []
        with open(self.datei, "r") as f:
            return json.load(f)

    def speichere_notizen(self, notizen):
        # Speichert Notizen in die JSON-Datei.
        with open(self.datei, "w") as f:
            json.dump(notizen, f, indent=4)

    def add_note(self, titel, text):
        # Fügt eine verschlüsselte Notiz hinzu.
        notizen = self.lade_notizen()
        verschluesselt = self.fernet.encrypt(text.encode()).decode()
        notizen.append({"titel": titel, "text": verschluesselt})
        self.speichere_notizen(notizen)
        print(f"Notiz '{titel}' gespeichert!")

    def list_notes(self):
        # Zeigt alle notizen an
        notizen = self.lade_notizen()
        if not notizen:
            print("Keine Notizen vorhanden.")
            return
        for note in notizen:
            entschluesselt = self.fernet.decrypt(note["text"].encode()).decode()
            print(f"Titel: {note['titel']}\nText: {entschluesselt}\n{'-'*30}")

    def delete_note(self, titel):
        # Löscht notizen
        notizen = self.lade_notizen()
        neue_notizen = [n for n in notizen if n["titel"] != titel]
        if len(neue_notizen) < len(notizen):
            self.speichere_notizen(neue_notizen)
            print(f"Notiz '{titel}' gelöscht!")
        else:
            print(f"Keine Notiz mit Titel '{titel}' gefunden.")


if __name__ == "__main__":
    manager = EncryptedNoteManager()

    while True:
        print("\n--- Encrypted Note Manager ---")
        print("1. Notiz hinzufügen")
        print("2. Notizen anzeigen")
        print("3. Notiz löschen")
        print("4. Beenden")
        wahl = input("Wähle eine Option: ")

        if wahl == "1":
            titel = input("Titel: ")
            text = input("Text: ")
            manager.add_note(titel, text)
        elif wahl == "2":
            manager.list_notes()
        elif wahl == "3":
            titel = input("Titel der zu löschenden Notiz: ")
            manager.delete_note(titel)
        elif wahl == "4":
            break
        else:
            print("Ungültige Eingabe!")