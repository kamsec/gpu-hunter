# canonical way but fails to set sequence tables to correct value - useless
# timestamp=$(date --utc +"%m-%d-%Y--%H-%M-%S")
# echo Creating backup at ${timestamp}
# pg_dump --format plain -U postgres -d postgres > /home/postgres/backups/backup_${timestamp}.sql  # backup in readable format
# pg_dump --format custom -U postgres -d postgres > /home/postgres/backups/backup_${timestamp}.dat  # backup for restoring

timestamp=$(date --utc +"%m-%d-%Y--%H-%M-%S")
backup_file_name="backup_${timestamp}.sql"
pg_dump --format plain -U postgres postgres > /home/postgres/backups/${backup_file_name}
echo "Created ${backup_file_name}"
