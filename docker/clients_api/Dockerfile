FROM python:3.12-slim

WORKDIR /app

COPY ./requirements.txt ./requirements.txt

RUN pip install --upgrade pip \
    && pip install --no-cache-dir -r ./requirements.txt

COPY ./certs ./certs

#COPY ./clients_api ./clients_api

ENTRYPOINT ["hypercorn", "clients_api.main:app", "--bind", "0.0.0.0:443", "--certfile", "certs/cert.pem", "--keyfile", "certs/key.pem", "--workers", "1", "--reload"]