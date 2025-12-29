import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime
import time
from plyer import notification 

PRODUCTS = [
    {"name": "iPhone 15", "url": "https://www.amazon.in/dp/B0CHX1W1XY", "target": 60000},
    {"name": "MacBook Air", "url": "https://www.amazon.in/dp/B091276S8W", "target": 75000},
]

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

def send_alert(name, price):
    notification.notify(
        title = "📉 PRICE DROP ALERT!",
        message = f"Bhai, {name} sasta ho gaya! Ab price ₹{price} hai.",
        timeout = 10
    )

def track_prices():
    print(f"--- Scraping Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---")
    with open('price_history.csv', mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        for item in PRODUCTS:
            try:
                res = requests.get(item['url'], headers=headers)
                soup = BeautifulSoup(res.content, 'html.parser')
                price_ele = soup.find(class_="a-price-whole")
                if price_ele:
                    # Yahan fix kiya hai: float use karke dot hataya hai
                    price_raw = price_ele.get_text().replace(",", "").strip()
                    current_price = int(float(price_raw))
                    
                    print(f"{item['name']}: ₹{current_price}")
                    
                    if current_price < item['target']:
                        send_alert(item['name'], current_price)
                    
                    writer.writerow([datetime.now().strftime('%Y-%m-%d %H:%M'), item['name'], current_price])
                time.sleep(2)
            except Exception as e:
                print(f"Error logic: {e}")

if __name__ == "__main__":
    track_prices()