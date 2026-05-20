import json
import os
from kafka import KafkaConsumer

TOPIC = os.getenv("KAFKA_TOPIC", "sensor-data")
BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
GROUP_ID = os.getenv("KAFKA_GROUP_ID", "raw-logger")

consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers=BOOTSTRAP,
    group_id=GROUP_ID,
    auto_offset_reset='earliest',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

print("Журнал данных запущен...")
for msg in consumer:
    data = msg.value
    print(f"Датчик {data['sensor_id']}: {data['temperature']}°C (партиция {msg.partition})")