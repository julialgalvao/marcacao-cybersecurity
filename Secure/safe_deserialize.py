import json

def load_data_safely(data):
    # parse seguro em JSON, não executa código
    return json.loads(data)

if __name__ == "__main__":
    payload = '{"name": "teste", "value": 42}'
    print(load_data_safely(payload))
