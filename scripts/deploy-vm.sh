# sh scripts/deploy-prod.sh

# old script, might not work !

echo "### Starting scripts/deploy-prod.sh ###"
read -s -p "Enter server password for sudo: " server_password

read -s -p "Enter Docker Hub auth token: " docker_password
echo "$docker_password" | docker login --username kamsec --password-stdin

echo "### Build images ###"
cp -v initial-data.json backend/backend/fixtures/initial-data.json
cp -v initial-data.json frontend/frontend/src/data/initial-data.json
cp -v initial-data.json scrapper/initial-data.json
docker-compose -f docker-compose.prod.yml build


echo "### Push to Docker Hub ###"
docker-compose -f docker-compose.prod.yml push


echo "### Deploy to Prod ###"
ssh -i ssh-key user@someip 'mkdir -p /home/user/gpu-hunter'
scp -i ssh-key docker-compose.prod.yml .env.prod initial-data.json user@someip:/home/user/gpu-hunter
ssh -i ssh-key user@someip 'mkdir -p /home/user/gpu-hunter/backend /home/user/gpu-hunter/postgres /home/user/gpu-hunter/frontend /home/user/gpu-hunter/scrapper'
scp -i ssh-key -r postgres user@someip:/home/user/gpu-hunter

# fix, the following lines do not work yet
echo "Running prod environment"
ssh -i ssh-key user@someip 'docker compose -f /home/user/gpu-hunter/docker-compose.prod.yml --env-file /home/user/gpu-hunter/.env.prod pull'
scp -i ssh-key scripts/gpu-hunter.service user@someip:/tmp/
scp -i ssh-key scripts/scrapper_cron user@someip:/tmp/


ssh -i ssh-key user@someip "echo $server_password | sudo -S mv /tmp/gpu-hunter.service /etc/systemd/system/"
ssh -i ssh-key user@someip "echo $server_password | sudo -S systemctl enable gpu-hunter.service"
ssh -i ssh-key user@someip "echo $server_password | sudo -S systemctl start gpu-hunter.service"

ssh -i ssh-key user@someip "echo $server_password | sudo -S mv /tmp/scrapper_cron /etc/cron.d/"
