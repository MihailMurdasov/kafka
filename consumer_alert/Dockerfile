FROM python:3.11-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY consumer_alert/consumer_alert.py /app/consumer_alert.py
CMD ["python", "consumer_alert.py"]