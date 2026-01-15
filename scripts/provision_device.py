import requests
import json

THINGSBOARD_HOST = "http://localhost:8080"
ACCESS_TOKEN = "YOUR_TENANT_JWT_TOKEN"

def create_device(name, device_type="default"):
    url = f"{THINGSBOARD_HOST}/api/device"
    headers = {
        "Content-Type": "application/json",
        "X-Authorization": f"Bearer {ACCESS_TOKEN}"
    }
    data = {
        "name": name,
        "type": device_type,
        "label": f"Industrial Asset: {name}"
    }
    response = requests.post(url, headers=headers, data=json.dumps(data))
    return response.json()

if __name__ == "__main__":
    print("Example provisioning script. Requires valid JWT token.")
    # device = create_device("CNC_Machine_01")
    # print(f"Device Created: {device['id']}")
