from kafka import KafkaProducer
import json

producer = KafkaProducer(
    bootstrap_servers='127.0.0.1:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

data = {
    "patient_id": "P1001",
    "first_name": "John",
    "last_name": "Doe",
    "gender": "male",
    "birth_date": "1990-01-01"
}

producer.send('patient-topic', data)
producer.flush()

print("Message sent to Kafka 🚀")
