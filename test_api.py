import requests

BASE_URL = "http://127.0.0.1:8000"

print("--- KIỂM TRA TRẠNG THÁI HỆ THỐNG ---")
health_response = requests.get(f"{BASE_URL}/health")
print(f"Status Code: {health_response.status_code}")
print(f"Response: {health_response.json()}\n")

print("--- KIỂM TRA PHÂN TÍCH CẢM XÚC TIN TỨC ---")
endpoint = f"{BASE_URL}/predict"

test_cases = [
    "The5ers just increased their maximum drawdown limit for funded accounts, allowing more breathing room.",
    "FTMO denies payouts due to a sudden change in their risk management algorithm."
]

for text in test_cases:
    payload = {"text": text}
    response = requests.post(endpoint, json=payload)
    
    print(f"Tin tức: {text}")
    if response.status_code == 200:
        data = response.json()
        print(f"Dự đoán: {data['sentiment']} (Độ tự tin: {data['confidence_score']})\n")
    else:
        print(f"Lỗi: {response.text}\n")