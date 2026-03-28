#!/bin/bash
set -e


echo "### Starting scripts/deploy-prod.sh ###"

# sh scripts/deploy-prod.sh
check_file_exist() {
  file="$1"
  if test -f "$file"; then
    echo "$file exists"
  else
    echo "$file does not exist. Stopping"; exit
  fi
}

echo "Checking if files exist"
check_file_exist .env
check_file_exist .env.prod
check_file_exist ssh-key

read -s -p "Enter user user password: " server_password && echo ''
read -s -p "Enter Docker Hub auth token: " docker_password && echo ''
read -p "What services should be deployed? [frontend-prod backend-prod scrapper-prod price-bot-prod] " -a services_to_deploy
[ ${#services_to_deploy[@]} -eq 0 ] && echo "No services provided. Exiting." && exit 1
for service in "${services_to_deploy[@]}"; do
  case $service in
    frontend-prod|backend-prod|scrapper-prod|price-bot-prod)
      echo "Proceeding with service $service"
      ;;
    *)
      echo "Invalid service: $service. Exiting." && exit 1
      ;;
  esac
done

read -p "Build ${services_to_deploy[*]}? [y/n] " is_build
[[ "$is_build" == "y" || "$is_build" == "n" ]] || { echo "Invalid input. Exiting."; exit 1;}
read -p "Push ${services_to_deploy[*]}? [y/n] " is_push
[[ "$is_push" == "y" || "$is_push" == "n" ]] || { echo "Invalid input. Exiting."; exit 1;}

echo "$docker_password" | docker login --username kamsec --password-stdin

if [ "$is_build" = "y" ]; then
    echo "### Build images ###"
    cp -v initial-data.json backend/backend/fixtures/initial-data.json
    cp -v initial-data.json frontend/frontend/src/data/initial-data.json
    cp -v initial-data.json scrapper/initial-data.json
    cp -v initial-data.json price-bot/initial-data.json
    docker-compose -f docker-compose.prod.yml --env-file .env.prod build ${services_to_deploy[@]}
elif [ "$is_build" = "prod" ]; then
    echo "is_build=$is_build - Skipping Build step"
fi


if [ "$is_build" = "y" ]; then
    echo "### Push to Docker Hub ###"
    docker-compose -f docker-compose.prod.yml --env-file .env.prod push ${services_to_deploy[@]}
elif [ "$is_build" = "prod" ]; then
    echo "is_push=$is_push - Skipping Push step"
fi


echo "### Deploy to Prod ###"

echo "Stop prod service"
ssh -i ssh-key user@some.server -p someport "echo $server_password | sudo -S systemctl stop gpu-hunter"

ssh -i ssh-key user@some.server -p someport 'mkdir -p /home/user/gpu-hunter'
scp -i ssh-key -P someport docker-compose.prod.yml .env.prod initial-data.json user@some.server:/home/user/gpu-hunter
ssh -i ssh-key user@some.server -p someport 'mkdir -p /home/user/gpu-hunter/backend /home/user/gpu-hunter/postgres /home/user/gpu-hunter/frontend /home/user/gpu-hunter/scrapper /home/user/gpu-hunter/price-bot'
scp -i ssh-key -P someport -r postgres user@some.server:/home/user/gpu-hunter

echo "Pulling docker images"
ssh -i ssh-key user@some.server -p someport 'docker compose -f /home/user/gpu-hunter/docker-compose.prod.yml --env-file /home/user/gpu-hunter/.env.prod pull'

echo "Installing service gpu-hunter.service"
scp -i ssh-key -P someport scripts/gpu-hunter.service user@some.server:/tmp/
ssh -i ssh-key user@some.server -p someport "echo $server_password | sudo -S mv /tmp/gpu-hunter.service /etc/systemd/system/"
ssh -i ssh-key user@some.server -p someport "echo $server_password | sudo -S systemctl enable gpu-hunter.service"
ssh -i ssh-key user@some.server -p someport "echo $server_password | sudo -S systemctl start gpu-hunter.service"

echo "Installing scrapper_cron job"
scp -i ssh-key -P someport scripts/scrapper_cron user@some.server:/tmp/
ssh -i ssh-key user@some.server -p someport "tr -d '\r' < /tmp/scrapper_cron > /tmp/scrapper_cron.temp && rm /tmp/scrapper_cron && cat /tmp/scrapper_cron.temp | crontab -"



# TODO add checking if required files exists with
# test -f /etc/resolv.conff && echo "exists." and error if they dont

# TODO add something like restore backup with sorting and restoring latest backup
# 1. add systemctl stop gpu-hunter at the begining
# 2. ssh -i ssh-key user@some.server -p someport "docker exec postgres-prod sh -c 'echo $backup_name | sh /home/postgres/restore_from_backup.sh'"

# equivalent to docker-compose -f docker-compose.yml up

# docker compose -f docker-compose.prod.yml --env-file .env.prod up postgres-prod backend-prod frontend-prod

# 13 * * * * docker compose -f docker-compose.prod.yml --env-file .env.prod run scrapper-prod sh -c "python main.py"
# docker compose -f docker-compose.prod.yml --env-file .env.prod run scrapper-prod sh -c "python main.py"

# TOOD on prod postgres is postgres-prod
# TODO
# change scrapper so it uses json instead of hardcoded settings.py
# consolidate frontend into one file
# correct msrps are already done - in backend json conf ( in frotnend they are wrong)


