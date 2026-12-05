import socket
import requests

def get_domain_info(domain):
    try:
        ip = socket.gethostbyname(domain)
        print(f"IP Address: {ip}")

        response = requests.get(
            f"https://ipapi.co/{ip}/json/",
            timeout=10
        )

        if response.status_code == 200:
            data = response.json()

            print("Organization:", data.get("org", "Unknown"))
            print("City:", data.get("city", "Unknown"))
            print("Country:", data.get("country_name", "Unknown"))
        else:
            print("Could not fetch IP information.")

    except Exception as e:
        print(f"Error: {e}")

get_domain_info("example.com")
