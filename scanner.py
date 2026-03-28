import socket

# Function to scan ports
def scan_ports(ip):
    print(f"\nScanning ports for {ip}...")
    for port in range(20, 100):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)
        result = sock.connect_ex((ip, port))
        if result == 0:
            print(f"   [+] Port {port} is OPEN")
        sock.close()

# Function to check if IP is active
def scan_ip(ip):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.5)
    result = sock.connect_ex((ip, 80))
    sock.close()
    return result == 0

# Main program
network = input("Enter network (example: 192.168.1.): ")

print("\nScanning network...\n")

found_devices = []

for i in range(1, 50):   # faster testing
    ip = network + str(i)
    if scan_ip(ip):
        print(f"[+] Device found: {ip}")
        found_devices.append(ip)

        scan_ports(ip)

print("\nScan Complete!")
print(f"Total devices found: {len(found_devices)}")