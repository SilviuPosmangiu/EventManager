#!/bin/bash

# Copiaza certificatul si cheia in certs/
# Ruleaza serverul local
# hypercorn app.main:app --bind 0.0.0.0:8443 --certfile certs/cert.pem --keyfile certs/key.pem --workers 1 --reload
