# sh scripts/run-dev.sh
echo "### Starting scripts/run-dev.sh ###"

cp -v initial-data.json backend/backend/fixtures/initial-data.json
cp -v initial-data.json frontend/frontend/src/data/initial-data.json
cp -v initial-data.json scrapper/initial-data.json
cp -v initial-data.json price-bot/initial-data.json

docker-compose up

