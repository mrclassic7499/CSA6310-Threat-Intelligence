import socket

host = input("Enter target host (e.g., scanme.nmap.org): ")

ports = [21, 22, 23, 25, 53, 80, 443, 3306, 8080]

print("\nScanning started...\n")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((host, port))

    if result == 0:
        print("Port", port, "is OPEN")
    else:
        print("Port", port, "is CLOSED")

    s.close()

print("\nScanning completed.")
