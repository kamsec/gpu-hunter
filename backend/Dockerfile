FROM python:3.8 as dev
WORKDIR /backend

# Keeps Python from generating .pyc files in the container
ENV PYTHONDONTWRITEBYTECODE=1

# Turns off buffering for easier container logging
ENV PYTHONUNBUFFERED=1

RUN apt-get update \
   && apt-get install -y netcat-openbsd

COPY requirements.txt .
RUN pip install -r requirements.txt


FROM dev as prod
COPY . .
