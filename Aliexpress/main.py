import json
import requests
import time
from urllib.parse import quote

cookies = {
    'aer_rh': '1815315208',
    'xman_f': 'urLtIhjBfuDXT3ADwU7b2cgY2C2hn6npMOOpkF4YVa8pFMhwY7uIAZLPFa3ERVzprSdfGegq4PAI0gjal4BOoKfTY4/eafF9GD3AlaITjNDMFwqcTcC/4g==',
    'xman_us_f': 'x_locale=ru_RU&x_l=0&x_c_chg=1&acs_rt=bb107633fb1540e8b84b9fb6a8d0d446',
    'aer_ec': 'QVzohWCDRQ9cZ8mdFy4AAAjhPLoEbuZnsggXDAzyZrkxbCJsTXZX4OhatmHaoX0mOMr8zhUlmaMIIo+nPioj7+p2n6WDmtoPmr595iUfC24=',
    'xman_t': '6Z3Ti41VahU/AYuwUdHRmNgXkIWjFgmZbbzhPqpRzp2Fncf2ASvu2m/JfW+XzmzE',
    'aer_abid': '2ff46d77399a0748..2847669316dd2d43',
    '_ga': 'GA1.2.28681486.1724840162',
    'tmr_lvidTS': '1631630926449',
    'tmr_lvid': '59411b279cc683985051785197a73588',
    '_ym_d': '1724840162',
    '_ym_uid': '16316309261055225889',
    'adrcid': 'AbFKb9j_TZqtl72Zv-HmQqQ',
    'cna': 'TqTHGe8KUz0CAS5GuNJOfu6K',
    'autoRegion': 'lastGeoUpdate=1724840157&countryCode=AM&latitude=40.1817&longitude=44.5099',
    'ae_ru_pp_v': '1.0.2',
    '_gid': 'GA1.2.930647263.1726225788',
    'aer_lang': 'ru_RU',
    'aep_usuc_f': 'b_locale=ru_RU&c_tp=AMD&region=AM&site=rus',
    'xlly_s': '1',
    'acs_3': '%7B%22hash%22%3A%2240a47f53e220d7da5392%22%2C%22nextSyncTime%22%3A1726663750771%2C%22syncLog%22%3A%7B%22224%22%3A1726577350771%2C%221228%22%3A1726577350771%2C%221230%22%3A1726577350771%7D%7D',
    'adrdel': '1726577351573',
    '_gac_UA-164782000-1': '1.1726655070.Cj0KCQjw9Km3BhDjARIsAGUb4nxW5Hc1nMagpq3XRLOMJjJQNsGDGv7c-nZ0v4LfhyTv2WDbAGfQA-YaAsJdEALw_wcB',
    '_ym_isad': '2',
    '_ym_visorc': 'b',
    'a_r_t_info': '%7B%22name%22%3A%22%22%2C%22id%22%3A%22%22%2C%22chinaName%22%3A%22%22%7D'
}

headers = {
    'accept': '*/*',
    'accept-language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
    'bx-v': '2.5.20',
    'content-type': 'application/json; charset=utf-8',
    'origin': 'https://aliexpress.ru',
    'priority': 'u=1, i',
    'referer': 'https://aliexpress.ru/wholesale?SearchText=book&isFavorite=y&g=y&page=1',
    'sec-ch-ua': '"Chromium";v="128", "Not;A=Brand";v="24", "Google Chrome";v="128"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': '',

}

json_data = {
    'catId': '',
    'isFavorite': 'y',
    'g': 'y',
    'page': 1,
    'searchText': 'book',
    'storeIds': [],
    'pgChildren': [],
    'aeBrainIds': [],
    'searchInfo': '',
    'source': 'direct',
}

parsed = []


def extract_search(search, page) -> dict:
    search1 = quote(search, encoding="utf-8")
    headers['referer'] = f'https://aliexpress.ru/wholesale?SearchText={search1}&isFavorite=y&g=y&page={page}'
    json_data['searchText'] = search
    json_data['page'] = page

    response = requests.get(
        'https://aliexpress.ru/aer-webapi/v1/search', 
        cookies=cookies, 
        headers=headers,
        json=json_data,
    )
        
    if response.status_code==200:
        try:
            response_data = response.json()
            return response_data
        except json.JSONDecodeError:
            print("Failed to parse the response as JSON.")
    else:
        print(f"Request failed with status code: {response.status_code}")




def result_count(response_data: dict) -> int:
    return response_data["data"]["breadcrumbs"]["resultsCount"]


def parse_search(response_data: dict)->list:
    response_products = response_data["data"]["productsFeed"]["products"]

    for item in response_products:
        item_characteristic = {}
        item_characteristic["product_url"] = item["productUrl"]
        item_characteristic["product_price"] = item["finalPrice"]
        item_characteristic["product_title"] = item["productTitle"]
        item_characteristic["product_rating"] = item["rating"]
        item_characteristic["product_sales"] = int(item["sales"])
        
        parsed.append(item_characteristic)
        


   

def pagination(search):
    response_data = extract_search(search, 1)
    results = result_count(response_data)
    pages_count = 10 if results>200 else results//20

    for page in range(1, pages_count+1):
        time.sleep(1)
        response_data = extract_search(search, page)
        parse_search(response_data)

def main():
    pagination(input())
    parsed_sorted = sorted(parsed, key=lambda x: x["product_rating"]*x["product_sales"], reverse=True)
    return [parsed_sorted[0], parsed_sorted[1], parsed_sorted[2], parsed_sorted[3], parsed_sorted[4]] if len(parsed_sorted)>5 else [*parsed_sorted]

if __name__=="__main__":
    best_results = main()
    for item in best_results:
        print(item["product_title"])
        print(item["product_url"])

