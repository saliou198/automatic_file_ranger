import os
import time
import shutil
import logging

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from file_manager import DOSSIER_SOURCE, MATIERES

DOSSIER_SOURCE = "/home/salioudieng/Downloads"

def classer_fichier(chemin_fichier):
    nom = os.path.basename(chemin_fichier).lower()
    for mot_cle, dossier in MATIERES.items():
        if mot_cle in nom:
            return dossier
    return None


class AutoRangeurHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        self._traiter(event.src_path)

    def on_modified(self, event):
        if event.is_directory:
            return
        self._traiter(event.src_path)

    def _traiter(self, chemin):
        nom = os.path.basename(chemin)
        dossier_cible = classer_fichier(chemin)
        if dossier_cible is None:
            dossier_cible = DOSSIER_SOURCE
        destination = os.path.join(DOSSIER_SOURCE, dossier_cible)
        os.makedirs(destination, exist_ok=True)
        dest_path = os.path.join(destination, nom)
        if os.path.exists(dest_path):
            logging.info(f"Ignoré (existe déjà) : {nom}")
            return
        try:
            time.sleep(1)
            shutil.move(chemin, dest_path)
            logging.info(f"Déplacé : {nom} → {dossier_cible}/")
        except Exception as e:
            logging.error(f"Erreur sur {nom} : {e}")


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s — %(message)s",
        datefmt="%H:%M:%S",
    )
    logging.info(f"Surveillance de : {DOSSIER_SOURCE}")
    event_handler = AutoRangeurHandler()
    observateur = Observer()
    observateur.schedule(event_handler, DOSSIER_SOURCE, recursive=False)
    observateur.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observateur.stop()
    observateur.join()


if __name__ == "__main__":
    main()
