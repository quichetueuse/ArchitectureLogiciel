# Exercice 4.1

```python
import time
import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC_PRESSION = "plateau/l1/remplisseuse/pression"
TOPIC_ETAT = "plateau/l1/remplisseuse/etat"


def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Connecté ({reason_code})")
    client.subscribe([
        ("plateau/+/+/pression", 1),
        ("plateau/l1/#", 1),
    ])


def on_message(client, userdata, msg):
    print(f"[REÇU] {msg.topic} = {msg.payload.decode()} (qos={msg.qos}, retain={msg.retain})")


def on_publish(client, userdata, mid, reason_code, properties):
    print(f"[ACK BROKER] mid={mid} ({reason_code})")


client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="simu-remplisseuse-l1",
    clean_session=False,
)
client.will_set(TOPIC_ETAT, payload="hors_ligne", qos=1, retain=True)
client.on_connect = on_connect
client.on_message = on_message
client.on_publish = on_publish

client.connect(BROKER, PORT, keepalive=10)
client.loop_start()

client.publish(TOPIC_ETAT, "en_ligne", qos=1, retain=True)
client.publish(TOPIC_PRESSION, "2.50", qos=1, retain=True)

for i in range(1, 16):
    qos = 0 if i % 2 == 1 else 1
    payload = f"seq={i} qos={qos} pression={2.0 + i * 0.05:.2f}"
    info = client.publish(TOPIC_PRESSION, payload, qos=qos)
    print(f"[ENVOI] mid={info.mid} -> {payload}")
    time.sleep(2)

client.loop_stop()

```
