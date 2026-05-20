1. Запуск инфраструктуры  
```bash
sudo docker-compose up -d
```

2. Запуск продюсера  
```bash
   pip install -r requirements.txt.  
   python producer.py.
```

3. Просмотр логов консьюмеров\
```bash
sudo docker logs -f consumer_raw
sudo docker logs -f consumer_alert
```
