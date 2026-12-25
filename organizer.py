import os
import shutil
from pathlib import Path

# Dictionnaire associant chaque catégorie aux extensions de fichiers correspondantes
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".json"],
}

def organize_folder(target_folder: str):
    folder_path = Path(target_folder).expanduser().resolve()

    if not folder_path.exists() or not folder_path.is_dir():
        print(f"Erreur : Le dossier '{folder_path}' n'existe pas.")
        return

    moved_count = 0

    for item in folder_path.iterdir():
        # Ignorer les dossiers et les fichiers cachés
        if item.is_dir() or item.name.startswith("."):
            continue

        file_ext = item.suffix.lower()
        destination_category = "Autres"

        # Trouver la bonne catégorie
        for category, extensions in CATEGORIES.items():
            if file_ext in extensions:
                destination_category = category
                break

        # Créer le sous-dossier de destination s'il n'existe pas
        dest_dir = folder_path / destination_category
        dest_dir.mkdir(exist_ok=True)

        # Gérer les doublons pour ne jamais écraser un fichier existant
        dest_file = dest_dir / item.name
        counter = 1
        while dest_file.exists():
            dest_file = dest_dir / f"{item.stem}_{counter}{item.suffix}"
            counter += 1

        shutil.move(str(item), str(dest_file))
        print(f"Déplacé : {item.name} -> {destination_category}/")
        moved_count += 1

    print(f"\nTerminé ! {moved_count} fichier(s) organisé(s).")

if __name__ == "__main__":
    print("=== TidyFolder - Organisateur de fichiers ===")
    chemin = input("Entrez le chemin du dossier à trier (ex: ~/Downloads) : ").strip()
    if chemin:
        organize_folder(chemin)
    else:
        print("Aucun chemin saisi. Opération annulée.")
