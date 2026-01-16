import requests
import csv
import time

item_list = [
    "Recoil Case",
    "Revolution Case",
    "Dreams & Nightmares Case",
    "Snakebite Case",
    "Fracture Case",
    "Clutch Case",
    "Prisma 2 Case",
    "Danger Zone Case",
    "CS20 Case",
    "Kilowatt Case",
    "AK-47 | Redline (Field-Tested)",
    "AK-47 | Slate (Field-Tested)",
    "AK-47 | Ice Coaled (Field-Tested)",
    "AK-47 | Legion of Anubis (Field-Tested)",
    "AK-47 | Elite Build (Field-Tested)",
    "AK-47 | Phantom Disruptor (Field-Tested)",
    "AK-47 | Frontside Misty (Field-Tested)",
    "M4A4 | The Emperor (Field-Tested)",
    "M4A4 | Neo-Noir (Field-Tested)",
    "M4A4 | Spider Lily (Field-Tested)",
    "M4A1-S | Decimator (Field-Tested)",
    "M4A1-S | Nightmare (Field-Tested)",
    "M4A1-S | Player Two (Field-Tested)",
    "M4A1-S | Leedstr. (Field-Tested)",
    "AWP | Asiimov (Battle-Scarred)",
    "AWP | Atheris (Field-Tested)",
    "AWP | Mortis (Field-Tested)",
    "AWP | PAW (Field-Tested)",
    "AWP | Chromatic Aberration (Field-Tested)",
    "AWP | Duality (Field-Tested)",
    "Desert Eagle | Printstream (Field-Tested)",
    "Desert Eagle | Conspiracy (Minimal Wear)",
    "USP-S | Kill Confirmed (Field-Tested)",
    "USP-S | Cortex (Field-Tested)",
    "USP-S | Cyrex (Field-Tested)",
    "Glock-18 | Vogue (Field-Tested)",
    "Glock-18 | Water Elemental (Field-Tested)",
    "Glock-18 | Moonrise (Field-Tested)",
    "P250 | See Ya Later (Field-Tested)",
    "Five-SeveN | Monkey Business (Field-Tested)"
]

print(f"Starting to fetch data for {len(item_list)} items...")
print("IMPORTANT: This will take about 2-3 minutes to avoid Steam bans.")

f = open('cs2_market_data.csv', 'w', newline='', encoding='utf-8')
writer = csv.writer(f)
writer.writerow(['Item Name', 'Price', 'Volume_24h', 'Category'])

for item_name in item_list:
    try:
        category = "Other"
        if "Case" in item_name:
            category = "Case"
        elif "AK-47" in item_name or "M4" in item_name:
            category = "Rifle"
        elif "AWP" in item_name:
            category = "Sniper"
        elif "Desert Eagle" in item_name or "USP-S" in item_name or "Glock" in item_name or "P250" in item_name:
            category = "Pistol"

        search_name = item_name.replace(' ', '%20').replace('|', '%7C').replace('&', '%26')
        url = f"http://steamcommunity.com/market/priceoverview/?appid=730&currency=1&market_hash_name={search_name}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            if data.get('success') == True:
                price = data.get('lowest_price', '0')
                volume = data.get('volume', '0')

                writer.writerow([item_name, price, volume, category])
                print(f"[OK] {item_name} -> {price}")
            else:
                print(f"[Skip] {item_name} (No data on Steam)")

        elif response.status_code == 429:
            print("!!! TOO MANY REQUESTS - Cooling down for 15 seconds !!!")
            time.sleep(15)

        else:
            print(f"[Error] {response.status_code} for {item_name}")

    except Exception as e:
        print(f"Script Error: {e}")

    time.sleep(4)

f.close()