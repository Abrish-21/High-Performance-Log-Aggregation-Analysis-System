# generator.py - Placeholder for the log sending script
import boto3
import json
import time
import random

# TODO: Replace with your chosen Kinesis or CloudWatch client setup
# client = boto3.client('firehose', region_name='eu-west-1') 

def generate_log_entry():
    """Simulates a standard application log entry."""
    status_codes = [200, 404, 500, 302]
    log_data = {
        "timestamp": time.time(),
        "user_id": random.randint(1000, 9999),
        "event_type": random.choice(["click", "login", "purchase", "error"]),
        "http_status": random.choice(status_codes),
        "latency_ms": random.randint(5, 800)
    }
    return json.dumps(log_data)

def send_logs():
    """Main function to continuously send log data."""
    print("Starting log stream simulation...")
    while True:
        log = generate_log_entry()
        # TODO: Implement the actual client.put_record logic here
        # print(f"Sending: {log}") 
        time.sleep(random.uniform(0.1, 0.5)) 

if __name__ == "__main__":
    send_logs()
