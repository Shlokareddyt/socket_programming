import socket
import json
import time
import random

SERVER_IP = "10.164.9.240"
PORT = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# =========================
# 🔹 ADD HANDSHAKE HERE
# =========================
hello_msg = {"type": "HELLO"}

print("Sending HELLO...")
sock.sendto(json.dumps(hello_msg).encode(), (SERVER_IP, PORT))

sock.settimeout(2)

try:
    data, _ = sock.recvfrom(1024)
    print("Handshake success:", json.loads(data.decode()))
except:
    print("⚠️ No handshake response, continuing anyway")

# =========================
# 🔹 MAIN LOOP (DO NOT TOUCH)
# =========================
seq = 1

while True:
    packet = {
        "type": "DATA",
        "seq": seq,
        "cpu": random.randint(10, 100),
        "memory": random.randint(20, 100),
        "disk": random.randint(30, 100)
    }

    print("Sending:", packet)

    sock.sendto(json.dumps(packet).encode(), (SERVER_IP, PORT))

    # wait for ACK (optional)
    try:
        sock.settimeout(2)
        data, _ = sock.recvfrom(1024)
        print("ACK:", json.loads(data.decode()))
    except:
        print("❌ No ACK received")

    seq += 1
    time.sleep(2)