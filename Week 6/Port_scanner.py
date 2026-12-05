import socket

def scan_ports():
    host = "127.0.0.1"
    ports = [80, 443, 22, 8080]
    open_ports = []

    for port in ports:

        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as sock:

            sock.settimeout(1)
            result = sock.connect_ex((host, port))

            if result == 0:
                open_ports.append(port)
                print(f"Port {port}: Open")
            else:
                print(f"Port {port}: Not reachable")

    return open_ports

open_ports = scan_ports()

print("Open ports:", open_ports)
print("Scan completed.")
