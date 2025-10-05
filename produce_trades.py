import pandas as pd
import json
from confluent_kafka import Producer
import time

# Kafka/Redpanda configuration
producer_config = {
    'bootstrap.servers': 'localhost:9092'
}
producer = Producer(producer_config)

# Load CSV
csv_file = "trades_data.csv"  # make sure this file exists in the same folder
df = pd.read_csv(csv_file)

# Delivery report callback
def delivery_report(err, msg):
    if err:
        print(f"Delivery failed: {err}")
    else:
        print(f"Produced message to {msg.topic()} [{msg.partition()}]")

# Stream each row as JSON
for index, row in df.iterrows():
    message = row.to_dict()
    producer.produce('trade-data', json.dumps(message).encode('utf-8'), callback=delivery_report)
    producer.flush()
    time.sleep(0.2)  # simulate real-time streaming

print("✅ All trade data published.")
