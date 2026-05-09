import json
from kafka import KafkaConsumer
import psycopg2

# Kafka Consumer
consumer = KafkaConsumer(
    'patient-topic',
    bootstrap_servers='127.0.0.1:9092',
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='medtech-group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

# PostgreSQL connection
from database_config import DB_CONFIG
conn = psycopg2.connect(**DB_CONFIG)

cursor = conn.cursor()

print("🚀 Consumer started... waiting for messages")

for message in consumer:
    data = message.value
    print("Received:", data)

    try:
        query = """
        INSERT INTO patients (patient_id, first_name, last_name, gender, birth_date)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            data["patient_id"],
            data["first_name"],
            data["last_name"],
            data["gender"],
            data["birth_date"]
        )

        cursor.execute(query, values)
        conn.commit()

        print("✅ Inserted into DB")

    except Exception as e:
        print("❌ Error:", e)
        conn.rollback()