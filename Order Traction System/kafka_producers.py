# kafka_producer.py
import json, uuid
from confluent_kafka import Producer

producer = Producer({'bootstrap.servers': 'localhost:9092'})

def send_order(user, item, quantity):
    order = {
        "order_id": str(uuid.uuid4()),
        "user": user,
        "item": item,
        "quantity": quantity
    }
    value = json.dumps(order).encode("utf-8")

    def delivery_report(err, msg):
        if err:
            print(f"Delivery failed: {err}")
        else:
            print(f"Delivered: {msg.value().decode('utf-8')}")

    producer.produce("orders", value=value, callback=delivery_report)
    producer.flush()
