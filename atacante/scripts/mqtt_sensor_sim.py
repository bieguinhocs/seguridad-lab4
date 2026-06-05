import time
import random
import json
import paho.mqtt.client as mqtt

BROKER = "192.168.100.10"
PORT = 1883
TOPIC = "sensores/sala_servidores"

try:
    from paho.mqtt.enums import CallbackAPIVersion
    client = mqtt.Client(callback_api_version=CallbackAPIVersion.VERSION1)
except Exception:
    client = mqtt.Client()

print(f"Conectando al broker {BROKER}...")
client.connect(BROKER, PORT, 60)

client.loop_start()

try:
    while True:
        temp = round(random.uniform(20.0, 25.0), 2)
        hum = round(random.uniform(40.0, 60.0), 2)
        payload = json.dumps({"temperatura": temp, "humedad": hum})
        
        print(f"Publicando en {TOPIC}: {payload}")
        client.publish(TOPIC, payload)
        time.sleep(2)
except KeyboardInterrupt:
    print("Simulacion detenida.")
finally:
    client.loop_stop()
    client.disconnect()
