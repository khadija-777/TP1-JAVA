from datetime import datetime

class JournalTaches:
    def __init__(self, nom_fichier="journal.txt"):
        self.nom_fichier = nom_fichier
        self._fichier = None

    # Context manager enter
    def __enter__(self):
        self._fichier = open(self.nom_fichier, "a", encoding="utf-8")
        return self

    # Method to register a task
    def enregistrer(self, tache: str):
        if self._fichier:
            timestamp = datetime.now().isoformat()
            self._fichier.write(f"{timestamp} — {tache}\n")
            self._fichier.flush()  # ensure write immediately

    # Optional method to read history in reverse chronological order
    def lire(self):
        try:
            with open(self.nom_fichier, "r", encoding="utf-8") as f:
                lignes = f.readlines()
            return lignes[::-1]  # reverse order
        except FileNotFoundError:
            return []

    # Context manager exit
    def __exit__(self, exc_type, exc_value, traceback):
        if self._fichier:
            self._fichier.close()
            self._fichier = None




if __name__ == "__main__":
    from time import sleep

    with JournalTaches() as journal:
        journal.enregistrer("Préparer la réunion du projet X")
        sleep(1)
        journal.enregistrer("Faire la revue de code")
        sleep(1)
        journal.enregistrer("Envoyer le rapport hebdomadaire")

    # Lire l’historique inverse
    print("\nHistorique (ordre inverse) :")
    journal_historique = JournalTaches().lire()
    for ligne in journal_historique:
        print(ligne.strip())
