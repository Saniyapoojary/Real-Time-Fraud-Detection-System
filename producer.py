import json
import time
import random

def generate_transaction():
    return {
        "amount": random.uniform(1, 100000)
    }

while True:
    transaction = generate_transaction()
    print("Sending transaction:", transaction)
    
    with open("stream.json", "w") as f:
        json.dump(transaction, f)
    
    time.sleep(3)