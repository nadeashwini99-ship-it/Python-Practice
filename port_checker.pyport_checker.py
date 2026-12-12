
import socket

def check_port(host, port):
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.settimeout(2)

        result = client.connect_ex((host, port))
        client.close()

        if result == 0:
            return "OPEN"
        else:
            return "CLOSED"

    except socket.gaierror:
        return "Invalid hostname"

    except Exception as error:
        return str(error)


def main():
    print("===== NETWORK PORT CHECKER =====")

    host = input("Enter your own server hostname: ").strip()

    ports = [80, 443, 21, 22, 25, 3306]

    print("\nChecking ports for:", host)

    for port in ports:
        status = check_port(host, port)
        print(f"Port {port}: {status}")


if __name__ == "__main__":
    main()
