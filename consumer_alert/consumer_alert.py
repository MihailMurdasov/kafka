import json
import os
import time
from collections import defaultdict
from kafka import KafkaConsumer

TOPIC = os.getenv("KAFKA_TOPIC", "sensor-data")
BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
GROUP_ID = os.getenv("KAFKA_GROUP_ID", "alert-engine")
ALERT_THRESHOLD = 35.0
WINDOW_SECONDS = 10

windows = defaultdict(list)

def check_alert(sensor_id):
    now = time.time()
    windows[sensor_id] = [
        (ts, temp) for ts, temp in windows[sensor_id]
        if now - ts <= WINDOW_SECONDS
    ]
    if not windows[sensor_id]:
        return None
    avg = sum(t for _, t in windows[sensor_id]) / len(windows[sensor_id])
    return avg

consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers=BOOTSTRAP,
    group_id=GROUP_ID,
    auto_offset_reset='earliest',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

print("Мониторинг температуры запущен...")
for msg in consumer:
    data = msg.value
    sensor = data["sensor_id"]
    temp = data["temperature"]
    ts = data["timestamp"]
    windows[sensor].append((ts, temp))
    avg = check_alert(sensor)
    if avg and avg > ALERT_THRESHOLD:
        print(f"АЛЕРТ! {sensor}: средняя {avg:.1f}°C за {WINDOW_SECONDS} сек")