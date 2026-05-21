from bs4 import BeautifulSoup
import json
import requests


def get_data(url):
    headers = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "sec-ch-ua": '"Chromium";v="128", "Not;A=Brand";v="24", "Google Chrome";v="128"',
        "user-agent": ""

    }

    req = requests.get(url=url, headers=headers)

    with open("index.html", "w", encoding="utf-8") as file:
        file.write(req.text)
    
    return BeautifulSoup(req.text, "lxml")
    
def get_hotel_cards(soup):
    hotels_cards = soup.find_all("div", class_="reviews-travel__info")
    all_hotels_card = {}
    for hotel_card in hotels_cards:
        all_hotels_card[hotel_card.find(class_="h4").text] = hotel_card.find("a").get("href")

    return all_hotels_card

def create_json_file(hotels_dict):
    with open("all_hotels_dict1.json", "w", encoding="utf-8") as file:
        json.dump(hotels_dict, file, indent=4, ensure_ascii=False)
    


def main():
    soup = get_data("https://www.tury.ru/hotel/most_luxe.php")
    hotels_dict = get_hotel_cards(soup)
    create_json_file(hotels_dict)
    
if __name__=="__main__":
    main()






