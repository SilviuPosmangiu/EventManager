FROM python:3.12-slim

WORKDIR /app

COPY ./requirements.txt ./requirements.txt

RUN pip install --upgrade pip \
    && pip install --no-cache-dir -r ./requirements.txt

#COPY ./auth_api ./auth_api

ENTRYPOINT ["python", "-m", "auth_api.server"]