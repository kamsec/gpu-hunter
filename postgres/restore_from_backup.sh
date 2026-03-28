read -p "Enter name of backup file " backup_name
psql -U postgres postgres < /home/postgres/backups/$backup_name
