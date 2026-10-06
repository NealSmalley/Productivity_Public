import cv2
import requests
import time
from pathlib import Path

from Datetime_helper import date_to_datetime
from Tables.Food_Simplifier_Table import get_all_simple_foods, create_food_simplifier_table, insert_simple_food
from Tables.Food_Table import insert_food


def barcode_scanner(file_path):
    detector = cv2.barcode.BarcodeDetector()
    img = cv2.imread(str(file_path))
    if img is None:
        raise FileNotFoundError("Could not load barcode.jpg")
    decoded_info, decoded_type, corners = detector.detectAndDecode(img)

    if not decoded_info:
        print(f"Barcode not found for {file_path}")

    # decoded_info is already a string in your OpenCV build
    barcode = decoded_info.strip()

    #print("Barcode:", barcode)
    #print("Barcode type:", decoded_type)

    url = f"https://world.openfoodfacts.org/api/v2/product/{barcode}.json"

    headers = {
        "User-Agent": "BarcodeScannerPractice/1.0 (contact email)",
        "Accept": "application/json",
    }

    response = requests.get(url, headers=headers, timeout=15)
    time.sleep(4.1)
    if response.status_code == 400:
        print(f"Food could not be found: {file_path}")
    if response.status_code != 200:
        print("Status:", response.status_code)
        print("Content type:", response.headers.get("content-type"))
        print("Text:", response.text)
    #response.raise_for_status()
    data = response.json()

    if data.get("status") != 1:
        print(f"Product not found in Open Food Facts: {file_path}")
        return None
    else:
        product = data.get("product", {})
        product_name = product.get("product_name", "Unknown")
        #print("Product:", product_name)
        return product_name
        #print("Brand:", product.get("brands", "Unknown"))


def food_list_maker():
    print("food_list_maker")
    folder = Path("/Users/nealsmalley/Desktop/Productivity/barcode/JPG")
    food_list = []
    for file in folder.iterdir():
        if file.is_file() and (file.suffix.lower() == ".jpg" or file.suffix.lower() == ".jpeg"):
            product_name = barcode_scanner(file)
            if product_name is not None:
                food_list.append(product_name.lower())
    return food_list

def food_simplifier(food_list):
    #print("food_simplifier")
    #print(f"food_list: {food_list}")
    simple_foods = get_all_simple_foods()
    #print(f"simple_foods: {simple_foods}")
    datetime = date_to_datetime("Dec 31 by 11:59pm", "9999")
    for food in food_list:
        match = 0
        #print("food: ", food)
        for simple_food in simple_foods:
            if simple_food in food:
                insert_food(simple_food, datetime, "9999")
                #print("simple_food: "+str(simple_food))
                match = 1
        #print("match: " + str(match))
        if match == 0:
            print("no simple food match for food: "+str(food))



# if __name__ == "__main__":





