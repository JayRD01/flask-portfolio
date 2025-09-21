FROM python:3.12-alpine

WORKDIR /app

COPY . .
EXPOSE 5000

RUN pip install flask

CMD [ "python", "-m", "flask", "--app", "app_web", "run", "--host=0.0.0.0" ]