import socket
import threading


# Gelen mesajları sürekli dinleyen fonksiyon
def receive_messages(sock):
  while True:
    try:
      data = sock.recv(1024)
      if not data:
        print("\n[-] Bağlantı karşı tarafça kapatıldı.")
        break
      print(f"\n[Karşı Taraf]: {data.decode('utf-8')}")
      print("Sen: ", end="", flush=True)
    except:
      break


# Mesaj gönderen fonksiyon
def send_messages(sock):
  while True:
    try:
      msg = input("Sen: ")
      if msg.lower() == "çıkış":
        sock.close()
        break
      sock.send(msg.encode("utf-8"))
    except:
      break


# Bağlantı kurulduğunda her iki yönlü iletişimi başlatan fonksiyon
def start_chat(sock):
  # Okuma ve yazma işlemlerini aynı anda yürütmek için ayrı thread'ler açıyoruz
  threading.Thread(target=receive_messages, args=(sock,), daemon=True).start()
  send_messages(sock)


# --- ANA PROGRAM ---
if __name__ == "__main__":
  print("=== P2P İKİ YÖNLÜ SOHBET UYGULAMASI ===")
  mode = input("1 - Dinle (Sunucu ol)\n2 - Bağlan (İstemci ol)\nSeçiminiz (1/2): ")

  if mode == "1":
    port = int(input("Dinlenecek port (örn: 5000): "))
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", port))
    server.listen(1)
    print(f"[*] {port} portunda dinleniyor, bağlantı bekleniyor...")

    conn, addr = server.accept()
    print(f"[+] Bağlantı sağlandı: {addr[0]}:{addr[1]}")
    start_chat(conn)

  elif mode == "2":
    ip = input("Bağlanılacak IP (Yerel test için 127.0.0.1): ")
    port = int(input("Bağlanılacak port: "))

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
      client.connect((ip, port))
      print(f"[+] Başarıyla bağlandı: {ip}:{port}")
      start_chat(client)
    except Exception as e:
      print(f"[-] Bağlantı hatası: {e}")