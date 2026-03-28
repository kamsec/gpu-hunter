ssh -i ssh-key user@some.server -p someport 'docker exec -it postgres-prod sh -c "/home/postgres/create_backup.sh"'
