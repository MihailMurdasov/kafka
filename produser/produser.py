import asyncio
import json
import random
import time
from aiokafka import AIOKafkaProducer

SENSORS = ["sensor-1", "sensor-2", "sensor-3"]
TOPIC = "sensor-data"
BOOTSTRAP = "localhost:9093"

async def produce():
    producer = AIOKafkaProducer(bootstrap_servers=BOOTSTRAP)
    await producer.start()
    try:
        while True:
            sensor_id = random.choice(SENSORS)
            temperature = round(random.uniform(20.0, 45.0), 2)
            data = {
                "sensor_id": sensor_id,
                "temperature": temperature,
                "timestamp": time.time()
            }
            await producer.send_and_wait(
                topic=TOPIC,
                key=sensor_id.encode('utf-8'),
                value=json.dumps(data).encode('utf-8')
            )
            print(f"Отправлено: {data}")
            await asyncio.sleep(1)
    finally:
        await producer.stop()

if __name__ == "__main__":
    asyncio.run(produce())