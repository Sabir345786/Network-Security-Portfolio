import requests

def black_box_recon():
    try:
        response = requests.head(
            "http://127.0.0.1:8080",
            timeout=5
        )

        print("Black Box Findings:")

        print("Server:",
              response.headers.get("Server", "Unknown"))

        print("Content-Type:",
              response.headers.get("Content-Type", "Unknown"))

        print("Status Code:", response.status_code)

    except Exception as e:
        print(f"Error: {e}")

black_box_recon()
