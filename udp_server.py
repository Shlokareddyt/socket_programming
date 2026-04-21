# udp_server.py
import socket
import json

SERVER_IP = "0.0.0.0"
PORT = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((SERVER_IP, PORT))

print("[SERVER] Running with handshake + ACK system...")

clients = {}  # to track connected clients

while True:
    data, addr = sock.recvfrom(1024)

    print("\nRAW RECEIVED:", data, "FROM:", addr)   # 🔥 DEBUG LINE

    try:
        message = json.loads(data.decode())
    except:
        print("❌ Invalid data received")
        continue

    # =========================
    # 🔹 HANDSHAKE PART
    # =========================
    if message.get("type") == "HELLO":
        print(f"✅ NEW CLIENT CONNECTED: {addr}")

        clients[addr] = True

        response = {
            "type": "ACK",
            "msg": "Connected to server"
        }

        sock.sendto(json.dumps(response).encode(), addr)
        continue

    # =========================
    # 🔹 DATA PACKETS
    # =========================
    if message.get("type") == "DATA":
        seq = message.get("seq")
        cpu = message.get("cpu")
        mem = message.get("memory")
        disk = message.get("disk")

        print(f"[FROM {addr}] SEQ={seq} CPU={cpu}% MEM={mem}% DISK={disk}%")

        # 🔹 ALERT LOGIC
        alert = None
        if cpu > 80:
            alert = "HIGH CPU"
        elif mem > 80:
            alert = "HIGH MEMORY"
        elif disk > 90:
            alert = "HIGH DISK"

        if alert:
            print("🚨 ALERT:", alert)

        # =========================
        # 🔹 SEND ACK BACK
        # =========================
        response = {
            "type": "ACK",
            "seq": seq,
            "alert": alert
        }

        sock.sendto(json.dumps(response).encode(), addr)