#!/bin/bash

BASE_DIR=$(pwd)
SOURCE="$BASE_DIR/data/source_files"
DEST="$BASE_DIR/data/backups"
LOG="$BASE_DIR/logs/backups.log"
DATE=$(date +%Y-%m-%d_%H-%M-%S)

echo "[$DATE] Backup start..." >> $LOG
tar -czf "$DEST/backup_$DATE.tar.gz" -C "$BASE_DIR/data" source_files 2>/dev/null

if [$? -eq 0]; then 
   echo "[$DATE] Succès" >> $LOG
else
  echo "[$DATE] Echec" >> $LOG
fi
