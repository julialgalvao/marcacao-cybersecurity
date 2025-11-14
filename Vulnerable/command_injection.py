import os

def ping(host):
    # vulnerável: concatenação de comando
    os.system(f"ping -c 1 {host}")

if __name__ == "__main__":
    ping("8.8.8.8; echo injected")  # demonstração de encadeamento
