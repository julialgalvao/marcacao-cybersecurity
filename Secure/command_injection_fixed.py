import subprocess

def ping(host):
    # usa argumento como lista para evitar shell injection
    subprocess.run(["ping", "-c", "1", host], check=True)

if __name__ == "__main__":
    ping("8.8.8.8")
