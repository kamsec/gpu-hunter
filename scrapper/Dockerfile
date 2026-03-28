FROM python:3.8 as dev

WORKDIR /scrapper

RUN apt update && apt upgrade -y

# Keeps Python from generating .pyc files in the container
ENV PYTHONDONTWRITEBYTECODE=1

# Turns off buffering for easier container logging
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install -r requirements.txt

# chrome driver
# RUN wget -nc https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
# RUN apt install -y -f ./google-chrome-stable_current_amd64.deb

# Install geckodriver for Selenium (required for firefox) (its not required anymore, I switched to webdriver_manager)
# RUN wget https://github.com/mozilla/geckodriver/releases/download/v0.32.2/geckodriver-v0.32.2-linux64.tar.gz
# RUN tar -xvzf geckodriver-v0.32.2-linux64.tar.gz && rm geckodriver-v0.32.2-linux64.tar.gz
# RUN chmod +x geckodriver
# RUN mv geckodriver /usr/local/bin/

# Install firefox executable for Selenium
RUN apt install -y firefox-esr
RUN export MOZ_HEADLESS=1

FROM dev as prod
COPY . .
