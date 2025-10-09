from datetime import *
import os
import dotenv
import random
import uuid
import time
import json
import certifi
from kafka import KafkaProducer

# Load the env variables in the file
dotenv.load_dotenv('../.env')

event_hub_namespace = os.getenv('EVENT_HUB_NAMESPACE')
event_hub_name = os.getenv('EVENT_HUB_NAME')
connection_string = os.getenv('EVENT_HUB_CONNECTION_STRING')

kafka_producer = KafkaProducer(
    bootstrap_servers=[f"{event_hub_namespace}:9093"],
    security_protocol="SASL_SSL",
    sasl_mechanism="PLAIN",
    sasl_plain_username="$ConnectionString",
    sasl_plain_password=connection_string,
    ssl_cafile=certifi.where(),
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# important constants
GENDERS = ["Male", "Female"]
DEPARTMENTS = ["Emergency", "Surgery", "ICU", "Pediatrics", "Oncology", "Cardiology", "General Medicine", "Dermatology"]


# Helper function to inject anomalies in the dataset
def inject_dirty_data(e):
    # Assume that there is a 5% chance in injecting the wrong or null age
    if random.random() <= 0.05:
        e['age'] = random.choice([random.randint(101, 150), None])

    # Assume that there is a 5% chance in injecting incorrect admission time
    if random.random() < 0.05:
        e["admission_time"] = (datetime.now() + timedelta(hours=random.randint(1, 72))).isoformat()

    # Assume that there is a 5% chance in injecting no gender
    if random.random() <= 0.05:
        e['gender'] = None

    return e


def generate_patient_event():
    admission_time = datetime.now() - timedelta(hours=random.randint(0, 72))
    discharge_time = admission_time + timedelta(hours=random.randint(0, 72))

    patient_event = {
        "patient_id": str(uuid.uuid4()),
        "gender": random.choice(GENDERS),
        "age": random.randint(5, 85),
        "department": random.choice(DEPARTMENTS),
        "admission_time": admission_time.isoformat(),
        "discharge_time": discharge_time.isoformat(),
        "bed_id": random.randint(1, 700),
        "hospital_id": random.randint(1, 7)  # Assume that there are 7 hospitals in the network
    }

    return inject_dirty_data(patient_event)


if __name__ == "__main__":
    while True:
        print(f'Generating Patient Event')
        print(f'-' * len('Generating Patient Event'))
        event = generate_patient_event()
        kafka_producer.send(event_hub_name, event)
        print(f'Sent to Event Hub: {event}')
        print(f'-' * len('Generating Patient Event'))
        time.sleep(1)