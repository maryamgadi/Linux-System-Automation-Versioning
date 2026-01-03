import os
import datetime

BACKUP_DIR="data/backups"
LOG_FILE="logs/backup.log"

def analyze():
    if not os.path.exists(BACKUP_DIR):
        print(f"Erreur : Le dossier {BACKUP_DIR} n'existe pas.")
        return
    all_files=os.listdir(BACKUP_DIR)
    tar_files=[f for f in all_files if f.endswith(".tar.gz")]
    total_size=0
    for f in tar_files:
        full_path = os.path.join(BACKUP_DIR, f)
        total_size += os.path.getsize(full_path)
    total_size_mb = total_size / (1024*1024)
    timestamp=datetime.datetime.now().strftime("%Y-%m-%d_%H:%M:%S")
    report=( f"\n[ANALYSE] {timestamp} \n"
             f"Fichiers trouvés : {len(tar_files)}\n"
             f"Espace disque total : {total_size_mb:.2f}MB")
    with open(LOG_FILE,"a")as f:
        f.write(report)
    print("Rapport ajouté au log avec succès.")
if __name__=="__main__":
    analyze()


