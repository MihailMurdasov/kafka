#!/bin/bash
until kafka-topics --bootstrap-server kafka:9092 --list; do
  sleep 2
done

kafka-topics --bootstrap-server kafka:9092 --create --topic sensor-data --partitions 3 --replication-factor 1 || \
kafka-topics --bootstrap-server kafka:9092 --alter --topic sensor-data --partitions 3