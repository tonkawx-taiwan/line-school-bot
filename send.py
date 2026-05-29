import requests

TOKEN = "165b4814ce1dc7cda28ee5dbae2ede7e"
GROUP_ID = "C8ddaf8742d40fbb68e665fe38fc852d0"

url = "https://api.line.me/v2/bot/message/push"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}"
}

data = {
    "to": GROUP_ID,
    "messages": [
        {
            "type": "text",
            "text": "📢 ประกาศ\nถึงเวลาเช็คชื่อนักเรียนแล้ว"
        }
    ]
}

res = requests.post(url, headers=headers, json=data)
print(res.status_code)
print(res.text)
