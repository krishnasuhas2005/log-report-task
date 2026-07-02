FROM python:3.11-slim@sha256:8357da99ae94ab51f47f2022d99d799047b3b4f6b21959325997b6a4a08bc795

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log