#!/bin/sh

if [ "$POSTGRES_HOST" = "postgres" ] || [ "$POSTGRES_HOST" = "postgres-prod" ]; then
    echo "Waiting for $POSTGRES_HOST ..."
    while ! nc -z $POSTGRES_HOST $POSTGRES_PORT; do
        sleep 0.2
    done
    echo "PostgreSQL started"
fi

# python manage.py createsuperuser --noinput 1> /dev/null 2> /dev/null
# python manage.py makemigrations --check
# python manage.py migrate
# python manage.py loaddata backend/fixtures/initial-data.json
# 1> /dev/null redirects stdout to /dev/null
# 2> /dev/null redirects stderr to /dev/null
# if python manage.py createsuperuser --noinput 1> /dev/null 2> /dev/null; then
#     echo "Created Superuser";
#     echo "Making migrations";
#     python manage.py makemigrations --check
#     python manage.py migrate
#     # python manage.py createsuperuser --noinput || true  # todo find better way of handing error when superuses exists already
#     echo "Loading initial-data";
#     python manage.py loaddata backend/fixtures/initial-data.json
# else
#     echo "Superuser already exists, skipping making migrations and loading initial-data";


python manage.py makemigrations --check
python manage.py migrate
python manage.py createsuperuser --noinput || true
python manage.py loaddata backend/fixtures/initial-data.json

echo "Running on ENVIRONMENT=$ENVIRONMENT"
if [ "$ENVIRONMENT" = "dev" ]; then
    python manage.py runserver ${BACKEND_HOST}:${BACKEND_PORT}
elif [ "$ENVIRONMENT" = "prod" ]; then
    gunicorn backend.wsgi:application --bind ${BACKEND_HOST}:${BACKEND_PORT}
fi
