FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

ENV PORT=6017
EXPOSE 6017

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "6017"]
