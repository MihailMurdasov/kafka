FROM python:3.11-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY consumer_raw/consumer_raw.py /app/consumer_raw.py
CMD ["python", "consumer_raw.py"]