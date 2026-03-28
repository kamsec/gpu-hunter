#!/bin/bash
# usage: sh scripts/restore_backup.sh backup_06-14-2023--20-51-20.sql
backup_name="$1"
ssh -i ssh-key user@some.server -p someport "docker exec postgres-prod sh -c 'echo $backup_name | sh /home/postgres/restore_from_backup.sh'"

# echo backup_06-14-2023--20-51-20.sql | sh restore_from_backup.sh
# ssh -i ssh-key user@some.server -p someport 'docker exec postgres-prod sh -c "/home/postgres/restore_from_backup.sh"'
