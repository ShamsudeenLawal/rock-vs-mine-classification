FROM python:3.11-slim

WORKDIR /code

COPY requirements.txt /code/requirements.txt

RUN pip install -r /code/requirements.txt

COPY app/ /code/app/

EXPOSE 5000

RUN fastapi dev /code/app/main.py




