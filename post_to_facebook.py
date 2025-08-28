import requests

# Replace with your page access token and page ID
ACCESS_TOKEN = "YOUR_PAGE_ACCESS_TOKEN"
PAGE_ID = "YOUR_PAGE_ID"

def post_to_facebook(message):
    url = f"https://graph.facebook.com/{PAGE_ID}/feed"
    payload = {
        "message": message,
        "access_token": ACCESS_TOKEN
    }
    response = requests.post(url, data=payload)
    if response.status_code == 200:
        print("✅ Post successful:", response.json())
    else:
        print("❌ Error:", response.text)

if __name__ == "__main__":
    post_to_facebook("Hello, Facebook! This is an automated post from Python 🚀")
