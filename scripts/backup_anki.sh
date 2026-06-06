 #!/bin/bash

ANKI_DIR="$HOME/Library/Application Support/Anki2/User 1" 
BACKUP_DIR="./backups"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_FILE="$BACKUP_DIR/anki_backup_$TIMESTAMP.tar.gz"

if [ ! -d "$ANKI_DIR" ]; then
  echo "Error: Anki directory not found at $ANKI_DIR"
  exit 1
fi

echo "Archiving Anki collection..."
tar -czf "$BACKUP_FILE" -C "$ANKI_DIR" collection.anki2

echo "Backup successful: $BACKUP_FILE"
