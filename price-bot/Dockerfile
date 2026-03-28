
FROM python:3.8.17-slim as dev

WORKDIR /price-bot

RUN apt update && apt upgrade -y

RUN apt install -y libpq-dev gcc

# Keeps Python from generating .pyc files in the container
ENV PYTHONDONTWRITEBYTECODE=1

# Turns off buffering for easier container logging
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install -r requirements.txt


FROM dev as prod
COPY . .
