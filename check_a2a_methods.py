import requests

url = "http://127.0.0.1:9000"

# Try different A2A method names
methods_to_try = [
    "send_message",
    "sendMessage", 
    "invoke",
    "chat",
    "message",
    "execute"
]

for method in methods_to_try:
    message_data = {
        "jsonrpc": "2.0",
        "method": method,
        "params": {"text": "hello"},
        "id": 1
    }
    
    response = requests.post(url, json=message_data)
    result = response.json()
    print(f"Method '{method}': {result.get('error', {}).get('code', 'SUCCESS')}")
    if 'error' not in result:
        print(f"  Success: {result}")
        break
