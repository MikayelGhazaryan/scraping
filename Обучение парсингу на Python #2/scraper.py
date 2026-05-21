from bs4 import BeautifulSoup
import csv
import json
import requests

# url = "https://health-diet.ru/table_calorie/?utm_source=leftMenu&utm_medium=table_calorie"

headers = {
    "Accept": "*/*",
    "User-Agent": ""
}

# req = requests.get(url, headers=headers)

# src = req.text




# with open(r"C:\Users\USER\Desktop\scraping\index.txt", "w", encoding="utf-8") as file:
#     file.write(src)


# with open("index.txt", encoding="utf-8") as file:
#     src = file.read()

# soup = BeautifulSoup(src, "lxml")

# all_items_href = soup.find_all(class_="mzr-tc-group-item-href")

# all_categories = {}
# for item in all_items_href:
#     item_name = item.text
#     item_link = "https://health-diet.ru"+item.get("href")
#     all_categories[item_name] = item_link


# with open("all_categories_dict.json", "w", encoding="utf-8") as file:
#     json.dump(all_categories, file, indent=4, ensure_ascii=False)

with open("all_categories_dict.json", encoding="utf-8") as file:
    all_categories = json.load(file)

count = 0
for category_name, category_href in all_categories.items():
    if count==0:
        req = requests.get(category_href, headers=headers)
        src = req.text
        with open(f"data/{category_name}.html", "w", encoding="utf-8") as file:
            file.write(src)

        with open(f"data/{category_name}.html", encoding="utf-8") as file:
            src = file.read()

        soup = BeautifulSoup(src, "lxml")

        table_head = soup.find(class_="uk-overflow-container").find("tr").find_all("th")

        with open(f"data/{category_name}.csv", "w", encoding="utf-8-sig") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow([item.text for item in table_head])

        #собираем данные продуктов

        products_data = soup.find(class_="uk-overflow-container").find("tbody").find_all("tr")
        
        for item in products_data:
            product_tds = item.find_all("td")

            title = product_tds[0].find("a").text
            calories = product_tds[1].text
            proteins = product_tds[2].text
            fats = product_tds[3].text
            carbohydrates = product_tds[4].text

            print(proteins)

            with open(f"data/{category_name}.csv", "a", encoding="utf-8-sig") as file:
                writer = csv.writer(file, delimiter=";")
                writer.writerow(
                    (
                        title,
                        calories,
                        proteins,
                        fats,
                        carbohydrates
                    )
                )

    count += 1



