## 1. Which base image do you want to use?
FROM python:3.15.0a3-slim

## 2. Set the working directory inside the container.
WORKDIR /usr/src/

ENV FLASK_ENV=development

## 3. Copy your source code file to the working directory inside the container.
COPY . .

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 3000

## 4. Define the command to run when the container starts.
CMD ["python", "./app.py"]