import networkx as nx
import matplotlib.pyplot as plt
import heapq
from collections import defaultdict

shopping_list = [
    "mixed vegetables",
    "eggs",
    "chicken broth",
    "pasta",
    "chili sauce",
    "sriracha sauce",
    "salmon",
    "beef consume"
]

item_locations = {
    "sesame oil": "asian foods",
    "onion": "produce",
    "garlic": "produce",
    "heavy cream": "milk",
    "mixed vegetables": "bag frozen vegetables",
    "soy sauce": "asian foods",
    "eggs" : "milk",
    "chicken broth" : "broth",
    "pasta" : "pasta",
    "chili sauce" : "asian foods",
    "sriracha sauce" : "asian foods",
    "salmon" : "frozen fish",
    "beef consume" : "broth",

}

aisle_specifics = {
    #1A
    "diapers" : "1A",
    "baby needs" : "1A",
    "baby foods" : "1A",
    "toys" : "1A",
    "office supplies" : "1A",
    "school supplies" : "1A",
    #2A
    "ribbon" : "2A",
    "books/magazines" : "2A",
    "candles" : "2A",
    "gift wrap" : "2A",
    #3A
    "greeting cards" : "3A",
    "birthday cards" : "3A",
    "seasonal" : "3A",
    "promotion" : "3A",
    #4A
    "vitamins" : "4A",
    "cough/cold" : "4A",
    "dental" : "4A",
    "feminine hygiene" : "4A",
    "deodorant" : "4A",
    "soap & lotion" : "4A",
    "haircare" : "4A",
    "cosmetic" : "4A",
    #5A
    "boxed juice" : "5A",
    "bottled juice" : "5A",
    "canned juice" : "5A",
    "can vegetables" : "5A",
    "canned fruit" : "5A",
    "dressing" : "5A",
    "condiments" : "5A",
    "pickles/olives" : "5A",
    #6A
    "soup" : "6A",
    "broth" : "6A",
    "ramin noodles" : "6A",
    "asian foods" : "6A",
    "tortillas/shells" : "6A",
    "masa/homing" : "6A",
    "hispanic foods" : "6A",
    "salsa" : "6A",
    #7A
    "boxed dinners" : "7A",
    "rice/beans" : "7A",
    "pasta" : "7A",
    "stuffing/potatoes" : "7A",
    "can meat/tuna" : "7A",
    "canned dinners" : "7A",
    "foil mixes" : "7A",
    "spaghetti sauce" : "7A",
    #8A
    "marshmallows" : "8A",
    "flour/sugar" : "8A",
    "pancake syrup" : "8A",
    "cake mixes" : "8A",
    "canned & soy milk" : "8A",
    "oils/spices" : "8A",
    "jello" : "8A",
    #9A
    "breakfast bars": "9A",
    "diet supplies" : "9A",
    "coffee/tea" : "9A",
    "filter/creamers" : "9A",
    "hot cereal" : "9A",
    "box cereal" : "9A",
    "granola" : "9A",
    "bag cereal" : "9A",
    #10A
    "bacon/hot dogs" : "10A",
    "lunch meat" : "10A",
    "dips & salsas" : "10A",
    "fresh meat" : "10A",
    "poultry" : "10A",
    "deli meat & cheese" : "10A",
    "deli sandwiches" : "10A",

    #4B
    "pastries" : "4B",
    "bread" : "4B",
    #5B
    "beer" : "5B",
    "soda" : "5B",
    "water" : "5B",
    #6B
    "beer1" : "6B",
    "chips" : "6B",
    #7B
    "cookies" : "7B",
    "gourmet snacks" : "7B",
    "saltine/grahams" : "7B",
    "snack crackers" : "7B",
    "multipack snacks" : "7B",
    "rice cakes" : "7B",
    "popcorn" : "7B",
    "candy" : "7B",
    #8B
    "cat litter" : "8B",
    "dry cat food" : "8B",
    "dry dog food" : "8B",
    "can dog food" : "8B",
    "pet snacks" : "8B",
    "pet supplies" : "8B",
    #9B
    "hardware electric" : "9B",
    "household cleaner" : "9B",
    "sponges" : "9B",
    "mops/brooms" : "9B",
    "dish detergent" : "9B",
    "detergent" : "9B",
    "fabric softener" : "9B",
    "bleach/softeners" : "9B",
    #10B
    "canning supplies" : "10B",
    "kitchenware" : "10B",
    "small plastics" : "10B",
    "paper towel" : "10B",
    "facial" : "10B",
    "toilet tissue" : "10B",
    #11B
    "frz. international" : "11B",
    "dinners" : "11B",
    "pizza" : "11B",
    "corn dogs" : "11B",
    #12B
    "bag frozen vegetables" : "12B",
    "frozen fish" : "12B",
    "stir fry vegetables" : "12B",
    "waffles" : "12B",
    "hash browns" : "12B",
    "froz. breads/rolls" : "12B",
    #13B
    "yogurt" : "13B",
    "biscuits" : "13B",
    "dough products" : "13B",
    "butter/margarine" : "13B",
    "frozen pies/fruits" : "13B",
    "whipped toppings" : "13B",
    "frozen juice" : "13B",
    "milk" : "13B",
    #bulk items 1
    "candies" : "bulk items 1",
    "gummi candies" : "bulk items 1",
    "jelly beans" : "bulk items 1",
    #bulk items 2
    "sunflower seeds" : "bulk items 2",
    "chocolates" : "bulk items 2",
    "candy bars" : "bulk items 2",
    #bulk items 3
    "raw nuts" : "bulk items 3",
    "dried fruit" : "bulk items 3",
    "tea bags" : "bulk items 3",
    #bulk items 4
    "sugar" : "bulk items 4",
    "flour" : "bulk items 4",
    "chocolate chips" : "bulk items 4",
    #bulk items 5
    "cereals" : "bulk items 5",
    "oatmeals" : "bulk items 5",
    "granola1" : "bulk items 5",
    #bulk items 6
    "spices" : "bulk items 6",
    "beans" : "bulk items 6",
    "instant potatoes" : "bulk items 6",
    #bulk items 7
    "pasta1" : "bulk items 7",
    "rice" : "bulk items 7",
    "parmesan" : "bulk items 7",
    #bulk items 8
    "trail mixes" : "bulk items 8",
    "popcorn1" : "bulk items 8",
    "snacks" : "bulk items 8",
    #produce
    "produce" : "produce"
}
aisle_direction = {
    #1A close
    "diapers" : "close",
    "baby needs" : "close",
    "baby foods" : "close",
    #far
    "toys" : "far",
    "office supplies" : "far",
    "school supplies" : "far",
    #2A close
    "ribbon" : "close",
    "books/magazines" : "close",
    #far
    "candles" : "far",
    "gift wrap" : "far",
    #3A
    #close
    "greeting cards" : "close",
    "birthday cards" : "close",
    #far
    "seasonal" : "far",
    "promotion" : "far",
    #4A
    #close
    "vitamins" : "close",
    "cough/cold" : "close",
    "dental" : "close",
    "feminine hygiene" : "close",
    #far
    "deodorant" : "far",
    "soap & lotion" : "far",
    "haircare" : "far",
    "cosmetic" : "far",
    #5A
    #close
    "boxed juice" : "close",
    "bottled juice" : "close",
    "canned juice" : "close",
    "can vegetables" : "close",
    #far
    "canned fruit" : "far",
    "dressing" : "far",
    "condiments" : "far",
    "pickles/olives" : "far",
    #6A
    #close
    "soup" : "close",
    "broth" : "close",
    "ramin noodles" : "close",
    "asian foods" : "close",
    #far
    "tortillas/shells" : "far",
    "masa/homing" : "far",
    "hispanic foods" : "far",
    "salsa" : "far",
    #7A
    #close
    "boxed dinners" : "close",
    "rice/beans" : "close",
    "pasta" : "close",
    "stuffing/potatoes" : "close",
    #far
    "can meat/tuna" : "far",
    "canned dinners" : "far",
    "foil mixes" : "far",
    "spaghetti sauce" : "far",
    #8A
    #close
    "marshmallows" : "close",
    "flour/sugar" : "close",
    "pancake syrup" : "close",
    "cake mixes" : "close",
    #far
    "canned & soy milk" : "far",
    "oils/spices" : "far",
    "jello" : "far",
    #9A
    #close
    "breakfast bars": "close",
    "diet supplies" : "close",
    "coffee/tea" : "close",
    "filter/creamers" : "close",
    #far
    "hot cereal" : "far",
    "box cereal" : "far",
    "granola" : "far",
    "bag cereal" : "far",
    #10A
    #close
    "bacon/hot dogs" : "close",
    "lunch meat" : "close",
    "dips & salsas" : "close",
    #far
    "fresh meat" : "far",
    "poultry" : "far",
    "deli meat & cheese" : "far",
    "deli sandwiches" : "far",

    #4B
    #far
    "pastries" : "far",
    "bread" : "far",
    #5B
    #close and far
    "beer" : "close and far",
    "soda" : "close and far",
    "water" : "close and far",
    #6B
    #close
    "beer1" : "close",
    #far
    "chips" : "far",
    #7B
    #close
    "cookies" : "close",
    "gourmet snacks" : "close",
    "saltine/grahams" : "close",
    "snack crackers" : "close",
    #far
    "multipack snacks" : "far",
    "rice cakes" : "far",
    "popcorn" : "far",
    "candy" : "far",
    #8B
    #close
    "cat litter" : "close",
    "dry cat food" : "close",
    "dry dog food" : "close",
    #far
    "can dog food" : "far",
    "pet snacks" : "far",
    "pet supplies" : "far",
    #9B
    #close
    "hardware electric" : "close",
    "household cleaner" : "close",
    "sponges" : "close",
    "mops/brooms" : "close",
    #far
    "dish detergent" : "far",
    "detergent" : "far",
    "fabric softener" : "far",
    "bleach/softeners" : "far",
    #10B
    #close
    "canning supplies" : "close",
    "kitchenware" : "close",
    "small plastics" : "close",
    #far
    "paper towel" : "far",
    "facial" : "far",
    "toilet tissue" : "far",
    #11B
    #close
    "frz. international" : "close",
    "dinners" : "close",
    #far
    "pizza" : "far",
    "corn dogs" : "far",
    #12B
    #close
    "bag frozen vegetables" : "close",
    "frozen fish" : "close",
    "stir fry vegetables" : "close",
    #far
    "waffles" : "far",
    "hash browns" : "far",
    "froz. breads/rolls" : "far",
    #13B
    #close
    "yogurt" : "close",
    "biscuits" : "close",
    "dough products" : "close",
    "butter/margarine" : "close",
    #far
    "frozen pies/fruits" : "far",
    "whipped toppings" : "far",
    "frozen juice" : "far",
    "milk" : "far",
    #bulk items 1
    "candies" : "",
    "gummi candies" : "",
    "jelly beans" : "",
    #bulk items 2
    "sunflower seeds" : "",
    "chocolates" : "",
    "candy bars" : "",
    #bulk items 3
    "raw nuts" : "",
    "dried fruit" : "",
    "tea bags" : "",
    #bulk items 4
    "sugar" : "",
    "flour" : "",
    "chocolate chips" : "",
    #bulk items 5
    "cereals" : "",
    "oatmeals" : "",
    "granola1" : "",
    #bulk items 6
    "spices" : "",
    "beans" : "",
    "instant potatoes" : "",
    #bulk items 7
    "pasta1" : "",
    "rice" : "",
    "parmesan" : "",
    #bulk items 8
    "trail mixes" : "",
    "popcorn1" : "",
    "snacks" : "",
    #produce
    "produce" : ""
}
aisle_location = {
    #1A
    "diapers" : "left",
    "baby needs" : "middle",
    "baby foods" : "right",
    "toys" : "left",
    "office supplies" : "middle",
    "school supplies" : "right",
    #2A
    "ribbon" : "left",
    "books/magazines" : "right",
    "candles" : "left",
    "gift wrap" : "right",
    #3A
    "greeting cards" : "left",
    "birthday cards" : "right",
    "seasonal" : "left",
    "promotion" : "right",
    #4A
    "vitamins" : "left",
    "cough/cold" : "middle",
    "dental" : "middle",
    "feminine hygiene" : "right",
    "deodorant" : "left",
    "soap & lotion" : "middle",
    "haircare" : "middle",
    "cosmetic" : "right",
    #5A
    "boxed juice" : "left",
    "bottled juice" : "middle",
    "canned juice" : "middle",
    "can vegetables" : "right",
    "canned fruit" : "left",
    "dressing" : "middle",
    "condiments" : "middle",
    "pickles/olives" : "right",
    #6A
    "soup" : "left",
    "broth" : "middle",
    "ramin noodles" : "middle",
    "asian foods" : "right",
    "tortillas/shells" : "left",
    "masa/homing" : "middle",
    "hispanic foods" : "middle",
    "salsa" : "right",
    #7A
    "boxed dinners" : "left",
    "rice/beans" : "middle",
    "pasta" : "middle",
    "stuffing/potatoes" : "right",
    "can meat/tuna" : "left",
    "canned dinners" : "middle",
    "foil mixes" : "middle",
    "spaghetti sauce" : "right",
    #8A
    "marshmallows" : "left",
    "flour/sugar" : "middle",
    "pancake syrup" : "middle",
    "cake mixes" : "right",
    "canned & soy milk" : "left",
    "oils/spices" : "middle",
    "jello" : "right",
    #9A
    "breakfast bars": "left",
    "diet supplies" : "middle",
    "coffee/tea" : "middle",
    "filter/creamers" : "right",
    "hot cereal" : "left",
    "box cereal" : "middle",
    "granola" : "middle",
    "bag cereal" : "right",
    #10A
    "bacon/hot dogs" : "left",
    "lunch meat" : "middle",
    "dips & salsas" : "right",
    "fresh meat" : "left",
    "poultry" : "middle",
    "deli meat & cheese" : "middle",
    "deli sandwiches" : "right",
    #4B
    "pastries" : "left",
    "bread" : "right",
    #5B
    "beer" : "left",
    "soda" : "middle",
    "water" : "right",
    #6B
    "beer1" : "middle",
    "chips" : "middle",
    #7B
    "cookies" : "left",
    "gourmet snacks" : "middle",
    "saltine/grahams" : "middle",
    "snack crackers" : "right",
    "multipack snacks" : "left",
    "rice cakes" : "middle",
    "popcorn" : "middle",
    "candy" : "right",
    #8B
    "cat litter" : "left",
    "dry cat food" : "middle",
    "dry dog food" : "right",
    "can dog food" : "left",
    "pet snacks" : "middle",
    "pet supplies" : "right",
    #9B
    "hardware electric" : "left",
    "household cleaner" : "middle",
    "sponges" : "middle",
    "mops/brooms" : "right",
    "dish detergent" : "left",
    "detergent" : "middle",
    "fabric softener" : "middle",
    "bleach/softeners" : "right",
    #10B
    "canning supplies" : "left",
    "kitchenware" : "middle",
    "small plastics" : "right",
    "paper towel" : "left",
    "facial" : "middle",
    "toilet tissue" : "right",
    #11B
    "frz. international" : "left",
    "dinners" : "right",
    "pizza" : "left",
    "corn dogs" : "right",
    #12B
    "bag frozen vegetables" : "left",
    "frozen fish" : "middle",
    "stir fry vegetables" : "right",
    "waffles" : "left",
    "hash browns" : "middle",
    "froz. breads/rolls" : "right",
    #13B
    "yogurt" : "left",
    "biscuits" : "middle",
    "dough products" : "middle",
    "butter/margarine" : "right",
    "frozen pies/fruits" : "left",
    "whipped toppings" : "middle",
    "frozen juice" : "middle",
    "milk" : "right",
    #bulk items 1
    "candies" : "",
    "gummi candies" : "",
    "jelly beans" : "",
    #bulk items 2
    "sunflower seeds" : "",
    "chocolates" : "",
    "candy bars" : "",
    #bulk items 3
    "raw nuts" : "",
    "dried fruit" : "",
    "tea bags" : "",
    #bulk items 4
    "sugar" : "",
    "flour" : "",
    "chocolate chips" : "",
    #bulk items 5
    "cereals" : "",
    "oatmeals" : "",
    "granola1" : "",
    #bulk items 6
    "spices" : "",
    "beans" : "",
    "instant potatoes" : "",
    #bulk items 7
    "pasta1" : "",
    "rice" : "",
    "parmesan" : "",
    #bulk items 8
    "trail mixes" : "",
    "popcorn1" : "",
    "snacks" : "",
    #produce
    "produce" : ""
}


def get_shopping_nodes(shopping_list, item_locations):
    locations = []

    for item in shopping_list:
        if item not in item_locations:
            print(f"No location f"
                  f"ound for {item!r}")
            continue

        location = item_locations[item]

        # Avoid visiting the same department repeatedly
        if location not in locations:
            locations.append(location)

    return locations




def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current = heapq.heappop(priority_queue)

        if current_distance > distances[current]:
            continue

        for neighbor, weight in graph[current]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    return distances, previous

def reconstruct_path(previous, start, destination):
    path = []
    current = destination

    while current is not None:
        path.append(current)

        if current == start:
            break

        current = previous[current]

    path.reverse()

    if not path or path[0] != start:
        return None

    return path

def nearest_neighbor_route(graph, start, locations):
    remaining = set(locations)
    current = start
    full_route = [start]
    total_distance = 0
    visit_order = []

    while remaining:
        distances, previous = dijkstra(graph, current)

        reachable = [
            location
            for location in remaining
            if distances.get(location, float("inf"))
            != float("inf")
        ]

        if not reachable:
            print(
                "Unreachable locations:",
                sorted(remaining)
            )
            break

        destination = min(
            reachable,
            key=lambda location: distances[location]
        )

        section = reconstruct_path(
            previous,
            current,
            destination
        )

        full_route.extend(section[1:])
        total_distance += distances[destination]
        visit_order.append(destination)

        remaining.remove(destination)
        current = destination

    return full_route, visit_order, total_distance



sign_graph = {
    "start" : [("baby foods", 1)],
    "produce" : [("baby foods", 1)],
    #1A
    "baby foods" : [("baby needs", 1), ("school supplies",1),("start", 1),("produce", 1)],
    "baby needs" : [("baby foods", 1), ("office supplies", 1), ("diapers", 1)],
    "diapers" : [("toys", 1), ("baby needs", 1)],
    "toys" : [("office supplies", 1), ("diapers", 1), ("ribbon", 2)],
    "office supplies" : [("toys", 1), ("baby needs", 1), ("school supplies", 1)],
    "school supplies" : [("office supplies", 1), ("baby foods", 1), ("books/magazines", 2)],
    #2A
    "books/magazines" : [("ribbon", 1), ("candles",1),("school supplies", 2)],
    "ribbon" : [("gift wrap", 1), ("books/magazines", 1),("toys",2)],
    "candles" : [("books/magazines", 1), ("gift wrap", 1), ("birthday cards", 2)],
    "gift wrap" : [("candles", 1), ("ribbon", 1), ("greeting cards", 2)],
    #3A
    "birthday cards" : [("promotion", 1), ("greeting cards", 1),("candles",2)],
    "greeting cards" : [("seasonal", 1), ("birthday cards", 1), ("gift wrap",2)],
    "promotion" : [("seasonal", 1), ("birthday cards", 1), ("feminine hygiene", 2)],
    "seasonal" : [("promotion", 1), ("greeting cards", 1),("vitamins", 2), ("bread", 3)],
    #4A
    "feminine hygiene" : [("cosmetic",1),("dental", 1),("promotion", 2)],
    "dental" : [("cough/cold",1), ("haircare", 1), ("feminine hygiene", 1)],
    "cough/cold" : [("vitamins", 1), ("soap & lotion", 1), ("dental", 1)],
    "vitamins" : [("deodorant", 1), ("cough/cold", 1),("water", 3),("seasonal", 2)],
    "deodorant" : [("vitamins", 1), ("soap & lotion", 1), ("water", 3), ("boxed juice", 2)],
    "soap & lotion" : [("deodorant", 1), ("cough/cold", 1), ("haircare", 1)],
    "haircare" : [("cosmetic", 1), ("dental", 1), ("soap & lotion", 1)],
    "cosmetic" : [("feminine hygiene", 1), ("haircare", 1),("can vegetables",2)],
    #5A
    "can vegetables" : [("canned juice", 1), ("pickles/olives", 1), ("cosmetic", 2)],
    "canned juice" : [("bottled juice", 1), ("condiments", 1), ("can vegetables", 1)],
    "bottled juice" : [("canned juice", 1), ("dressings", 1), ("boxed juice", 1)],
    "boxed juice" : [("canned fruit", 1), ("bottled juice", 1), ("beer1", 3),("deodorant",2)],
    "pickles/olives" : [("can vegetables", 1), ("condiments", 1), ("asian foods", 2)],
    "condiments" : [("pickles/olives",1),("canned juice", 1), ("dressings", 1)],
    "dressings" : [("condiments", 1), ("bottled juice", 1), ("canned fruit", 1)],
    "canned fruit" : [("dressings", 1),("boxed juice", 1), ("chips", 3), ("soup", 2)],
    #6A
    "asian foods" : [("salsa", 1), ("ramin noodles", 1),("pickles/olives", 2)],
    "ramin noodles" : [("broth", 1), ("hispanic foods", 1), ("asian foods", 1)],
    "broth" : [("soup",1),("masa/homing",1),("ramin noodles",1)],
    "soup" : [("broth",1),("tortillas/shells", 1),("snack crackers",3),("canned fruit",2)],
    "salsa" : [("asian foods", 1),("hispanic foods", 1),("stuffing/potatoes", 2)],
    "hispanic foods" : [("salsa", 1), ("ramin noodles", 1), ("masa/homing", 1)],
    "masa/homing" : [("hispanic foods", 1), ("broth", 1),("tortillas/shells", 1)],
    "tortillas/shells" : [("masa/homing", 1), ("soup", 1), ("candy", 3),("boxed dinners", 2)],
    #7A
    "stuffing/potatoes" : [("spaghetti sauce", 1), ("pasta",1),("salsa",2)],
    "pasta" : [("stuffing/potatoes", 1), ("foil mixes", 1),("rice/beans", 1)],
    "rice/beans" : [("pasta",1),("canned dinners",1),("boxed dinners", 1)],
    "boxed dinners" : [("can meat/tuna",1),("rice/beans",1),("dry dog food", 3),("tortillas/shells", 2)],
    "spaghetti sauce" : [("stuffing/potatoes", 1), ("foil mixes", 1),("cake mixes", 2)],
    "foil mixes" : [("spaghetti sauce", 1), ("pasta", 1), ("canned dinners", 1)],
    "canned dinners" : [("foil mixes", 1), ("rice/beans", 1), ("can meat/tuna", 1)],
    "can meat/tuna" : [("canned dinners", 1), ("boxed dinners", 1), ("pet supplies", 3),("marshmallows", 2)],
    #8A
    "cake mixes" : [("jello", 1),("pancake syrup", 1),("spaghetti sauce", 2),("candies", 3)],
    "pancake syrup" : [("cake mixes", 1),("oils/spices", 1),("flour/sugar", 1)],
    "flour/sugar" : [("pancake syrup", 1), ("canned & soy milk", 1), ("marshmallows", 1)],
    "marshmallows" : [("flour/sugar", 1), ("canned & soy milk", 1), ("mops/brooms", 3),("can meat/tuna", 2)],
    "jello" : [("cake mixes", 1), ("oils/spices", 1), ("filter/creamers", 2),("sunflower seeds", 3)],
    "oils/spices" : [("jello", 1),("pancake syrup", 1), ("canned & soy milk", 1)],
    "canned & soy milk" : [("oils/spices", 1), ("flour/sugar", 1), ("marshmallows", 1), ("bleach/softeners", 3), ("breakfast bars", 2)],
    #9A
    "filter/creamers" : [("bag cereal", 1),("coffee/tea", 1),("jello", 2),("raw nuts", 3)],
    "coffee/tea" : [("filter/creamers", 1), ("granola", 1), ("diet supplies", 1)],
    "diet supplies" : [("coffee/tea", 1), ("box cereal", 1), ("breakfast bars", 1)],
    "breakfast bars" : [("diet supplies", 1), ("hot cereal", 1),("small plastics", 3),("canned & soy milk", 2)],
    "bag cereal" : [("filter/creamers", 1), ("granola", 1), ("dips & salsas", 2),("sugar", 3)],
    "granola" : [("bag cereal", 1), ("coffee/tea", 1), ("box cereal", 1)],
    "box cereal" : [("granola", 1), ("diet supplies", 1), ("hot cereal", 1)],
    "hot cereal" : [("box cereal", 1), ("breakfast bars", 1),("toilet tissue", 3), ("bacon/hot dogs", 2)],
    #10A
    "dips & salsas" : [("deli sandwiches", 1),("deli meat & cheese", 1), ("lunch meat", 1), ("bag cereal", 2), ("cereals", 3)],
    "lunch meat" : [("dips & salsas", 1), ("poultry", 1), ("bacon/hot dogs", 1)],
    "bacon/hot dogs" : [("lunch meat", 1), ("fresh meat", 1), ("dinners", 3), ("hot cereal", 2)],
    "deli sandwiches" : [("dips & salsas", 1), ("deli meat & cheese", 1),("spices", 3),("pasta1", 3), ("trail mixes", 3)],
    "deli meat & cheese" : [("deli sandwiches", 1),("dips & salsas", 1), ("poultry", 1)],
    "poultry" : [("deli meat & cheese", 1), ("lunch meat", 1), ("fresh meat", 1)],
    "fresh meat" : [("poultry", 1), ("bacon/hot dogs", 1), ("corn dogs", 3),("stir fry vegetables", 4), ("froz. breads/rolls", 4)],
    #4B
    "bread" : [("pastries", 1), ("water", 2),("seasonal",3)],
    "pastries" : [("bread", 1), ("beer", 2)],
    #5B
    "soda" : [("water", 1),("beer", 1)],
    "water" : [("vitamins", 3),("deodorant", 3),("beer1",2),("bread",2), ("soda", 1)],
    "beer": [("beer1", 2),("pastries",2), ("soda", 1)],
    #6B
    "beer1" : [("chips", 1),("water", 2), ("beer", 2), ("boxed juice", 3)],
    "chips" : [("cookies", 2), ("beer1", 1), ("snack crackers", 2),("canned fruit", 3)],
    #7B
    "snack crackers" : [("candy", 1), ("saltine/grahams", 1), ("chips", 2),("soup", 3)],
    "saltine/grahams" : [("snack crackers", 1), ("popcorn", 1), ("gourmet snacks", 1)],
    "gourmet snacks" : [("saltine/grahams", 1), ("rice cakes", 1), ("cookies", 1)],
    "cookies" : [("multipack snacks", 1),("gourmet snacks", 1), ("chips", 2)],
    "candy" : [("snack crackers", 1),("popcorn", 1),("dry dog food", 2),("tortillas/shells", 3)],
    "popcorn" : [("candy", 1),("saltine/grahams", 1), ("rice cakes", 1)],
    "rice cakes" : [("popcorn", 1),("gourmet snacks", 1),("multipack snacks",1)],
    "multipack snacks" : [("cookies", 1), ("rice cakes", 1), ("cat litter", 2)],
    #8B
    "dry dog food" : [("dry cat food", 1), ("pet supplies", 1),("candy", 2),("boxed dinners",3)],
    "dry cat food" : [("dry dog food", 1), ("cat litter", 1), ("pet snacks", 1)],
    "cat litter" : [("can dog food", 1), ("dry cat food", 1),("multipack snacks", 2)],
    "pet supplies" : [("dry dog food", 1), ("pet snacks", 1), ("mops/brooms", 2),("can meat/tuna", 3)],
    "pet snacks" : [("pet supplies", 1), ("dry cat food", 1), ("can dog food", 1)],
    "can dog food" : [("pet snacks", 1), ("cat litter", 1), ("hardware/electric", 2)],

    #9B
    "mops/brooms" : [("bleach/softeners", 1), ("sponges", 1),("marshmallows", 3), ("pet supplies",2)],
    "sponges" : [("mops/brooms", 1), ("fabric softener", 1), ("household cleaner", 1)],
    "household cleaner" : [("sponges", 1), ("detergent", 1), ("hardware/electric", 1)],
    "hardware/electric" : [("household cleaner", 1), ("dish detergent", 1),("can dog food", 2)],
    "bleach/softeners" : [("mops/brooms", 1), ("fabric softener", 1), ("small plastics", 2),("canned & soy milk", 3)],
    "fabric softener" : [("bleach/softeners", 1), ("sponges", 1), ("detergent", 1)],
    "detergent" : [("fabric softener", 1), ("household cleaner", 1), ("dish detergent", 1)],
    "dish detergent" : [("detergent", 1), ("hardware/electric", 1), ("canning supplies", 2)],
    #10B
    "small plastics" : [("kitchenware", 1), ("toilet tissue", 1),("bleach/softeners", 2),("breakfast bars", 3)],
    "kitchenware" : [("small plastics", 1), ("facial", 1), ("canning supplies", 1)],
    "canning supplies" : [("kitchenware", 1), ("paper towel", 1),("dish detergent", 2)],
    "toilet tissue" : [("small plastics", 1), ("facial", 1), ("dinners", 2), ("hot cereal", 3)],
    "facial" : [("toilet tissue", 1), ("kitchenware", 1), ("paper towel", 1)],
    "paper towel" : [("facial", 1), ("canning supplies", 1), ("frz. international", 2)],
    #11B
    "dinners" : [("corn dogs", 1), ("frz. international", 1),("toilet tissue", 2),("bacon/hot dogs", 3)],
    "frz. international" : [("dinners", 1), ("pizza", 1),("paper towel", 2)],
    "corn dogs" : [("dinners", 1), ("pizza", 1), ("stir fry vegetables", 2), ("fresh meat", 3)],
    "pizza" : [("corn dogs", 1), ("frz. international", 1), ("bag frozen vegetables", 2)],
    #12B
    "stir fry vegetables" : [("froz. breads/rolls", 1), ("frozen fish", 1), ("corn dogs", 2),("fresh meat", 4)],
    "frozen fish" : [("stir fry vegetables", 1), ("hash browns", 1), ("bag frozen vegetables", 1)],
    "bag frozen vegetables" : [("waffles", 1), ("frozen fish", 1),("pizza",2)],
    "froz. breads/rolls" : [("stir fry vegetables", 1), ("hash browns", 1), ("butter/margarine", 2),("fresh meat", 4)],
    "hash browns" : [("froz. breads/rolls", 1), ("frozen fish", 1), ("waffles", 1)],
    "waffles" : [("hash browns", 1), ("bag frozen vegetables", 1), ("yogurt", 2)],
    #13B
    "butter/margarine" : [("milk", 1), ("dough products", 1),("froz. breads/rolls",2)],
    "dough products" : [("butter/margarine", 1), ("frozen juice", 1), ("biscuits", 1)],
    "biscuits" : [("dough products", 1), ("whipped toppings", 1), ("yogurt", 1)],
    "yogurt" : [("biscuits", 1), ("frozen pies/fruits", 1), ("waffles", 2)],
    "milk" : [("butter/margarine", 1), ("frozen juice", 1)],
    "frozen juice" : [("milk", 1), ("dough products", 1), ("whipped toppings", 1)],
    "whipped toppings" : [("frozen juice", 1), ("biscuits", 1), ("frozen pies/fruits", 1)],
    "frozen pies/fruits" : [("whipped toppings", 1), ("yogurt", 1)],
    #bulk items 1
    "jelly beans" : [("gummi candies", 1), ("candy bars", 2)],
    "gummi candies" : [("jelly beans", 1), ("candies", 1)],
    "candies" : [("gummi candies", 1), ("cake mixes", 3), ("sunflower seeds", 2)],
    # bulk items 2
    "candy bars" : [("chocolates", 1), ("tea bags", 1),("jelly beans",2)],
    "chocolates" : [("candy bars", 1), ("dried fruit", 1),("sunflower seeds", 1)],
    "sunflower seeds" : [("chocolates", 1), ("raw nuts", 1), ("jello", 3),("candies", 2)],
    #bulk items 3
    "tea bags" : [("candy bars", 1), ("dried fruit", 1), ("chocolate chips", 2)],
    "dried fruit" : [("tea bags", 1), ("chocolates", 1), ("raw nuts", 1)],
    "raw nuts" : [("dried fruit", 1), ("sunflower seeds", 1), ("filter/creamers",3), ("sugar",2)],
    #bulk items 4
    "chocolate chips" : [("granola1",1), ("flour",1),("tea bags", 2)],
    "flour" : [("chocolate chips", 1),("oatmeals", 1), ("sugar", 1)],
    "sugar" : [("flour", 1), ("cereals", 1), ("bag cereal", 3),("raw nuts", 2)],
    #bulk items 5
    "granola1" : [("chocolate chips", 1), ("oatmeals", 1), ("instant potatoes", 2)],
    "oatmeals" : [("granola1", 1), ("flour", 1), ("cereals", 1)],
    "cereals" : [("oatmeals", 1), ("sugar", 1), ("dips & salsas",3), ("spices",2)],
    #bulk items 6
    "instant potatoes" : [("parmesan", 1), ("beans", 1),("granola1", 2)],
    "beans" : [("instant potatoes", 1), ("rice", 1), ("spices", 1)],
    "spices" : [("beans", 1), ("pasta1",1), ("deli sandwiches", 3),("cereals", 2)],
    #bulk items 7
    "parmesan" : [("instant potatoes", 1), ("rice", 1), ("snacks", 2)],
    "rice" : [("parmesan", 1), ("beans", 1), ("pasta1", 1)],
    "pasta1" : [("rice", 1), ("spices", 1), ("deli sandwiches", 3), ("trail mixes", 2)],
    #bulk items 8
    "snacks" : [("popcorn1", 1),("parmesan", 2)],
    "popcorn1" : [("trail mixes", 1),("snacks",1)],
    "trail mixes" : [("deli sandwiches", 3),("pasta1", 2), ("popcorn1", 1)]
}

def validate_graph(graph, start=None, undirected=True):
    errors = []
    warnings = []

    # Check every node and connection
    for node, connections in graph.items():
        if not isinstance(connections, list):
            errors.append(
                f"{node!r}: connections must be a list"
            )
            continue

        seen_neighbors = set()

        for connection in connections:
            # Must be a tuple/list containing two values
            if (
                not isinstance(connection, (tuple, list))
                or len(connection) != 2
            ):
                errors.append(
                    f"{node!r}: invalid connection {connection!r}; "
                    "expected (neighbor, weight)"
                )
                continue

            neighbor, weight = connection

            # Neighbor must exist
            if neighbor not in graph:
                errors.append(
                    f"{node!r} connects to missing node {neighbor!r}"
                )

            # Weight must be numeric
            if not isinstance(weight, (int, float)):
                errors.append(
                    f"{node!r} -> {neighbor!r}: "
                    f"weight {weight!r} is not numeric"
                )
                continue

            # Dijkstra cannot use negative weights
            if weight < 0:
                errors.append(
                    f"{node!r} -> {neighbor!r}: "
                    "Dijkstra cannot use negative weights"
                )

            # Check self-loops
            if node == neighbor:
                warnings.append(
                    f"{node!r} connects to itself"
                )

            # Check duplicate neighbors
            if neighbor in seen_neighbors:
                warnings.append(
                    f"{node!r} lists {neighbor!r} more than once"
                )

            seen_neighbors.add(neighbor)

            # Check reverse connection for undirected graphs
            if undirected and neighbor in graph:
                reverse_connections = graph[neighbor]

                reverse_matches = [
                    reverse_weight
                    for reverse_node, reverse_weight in reverse_connections
                    if reverse_node == node
                ]

                if not reverse_matches:
                    errors.append(
                        f"Missing reverse connection: "
                        f"{neighbor!r} -> {node!r}"
                    )
                elif weight not in reverse_matches:
                    errors.append(
                        f"Weight mismatch: "
                        f"{node!r} -> {neighbor!r} has weight {weight}, "
                        f"but the reverse connection has "
                        f"{reverse_matches}"
                    )

    # Check whether nodes are reachable from start
    if start is not None:
        if start not in graph:
            errors.append(f"Starting node {start!r} does not exist")
        else:
            visited = set()
            stack = [start]

            while stack:
                current = stack.pop()

                if current in visited:
                    continue

                visited.add(current)

                for connection in graph[current]:
                    if (
                        isinstance(connection, (tuple, list))
                        and len(connection) == 2
                    ):
                        neighbor, _ = connection

                        if neighbor in graph and neighbor not in visited:
                            stack.append(neighbor)

            unreachable = set(graph) - visited

            if unreachable:
                errors.append(
                    f"Nodes unreachable from {start!r}: "
                    f"{sorted(unreachable)}"
                )

    print(f"Nodes: {len(graph)}")
    print(
        "Connections:",
        sum(len(connections) for connections in graph.values())
    )

    if errors:
        print("\nERRORS:")

        for error in errors:
            print(f"- {error}")
    else:
        print("\nNo structural errors found.")

    if warnings:
        print("\nWARNINGS:")

        for warning in warnings:
            print(f"- {warning}")

    return errors, warnings

def get_items_by_location(shopping_list, item_locations):
    items_by_location = defaultdict(list)

    for item in shopping_list:
        location = item_locations.get(item)

        if location is None:
            print(f"Warning: no location found for {item!r}")
            continue

        items_by_location[location].append(item)

    return items_by_location

if __name__ == '__main__':
    shopping_nodes = get_shopping_nodes(
        shopping_list,
        item_locations
    )

    items_by_location = get_items_by_location(
        shopping_list,
        item_locations
    )


    route, visit_order, distance = nearest_neighbor_route(
        sign_graph,
        "start",
        shopping_nodes
    )

    # print("\nDepartment order:")
    #
    # for visit in visit_order:
    #     items = items_by_location.get(visit, [])
    #     item_text = ", ".join(items)
    #
    #     print(f"{visit}: {item_text}")

    print("Aisle Name order:")

    aisle_order = []

    for visit in visit_order:
        if "bulk item" in visit or "produce" in visit:
            aisle_description = aisle_specifics[visit]
        else:
            aisle_description = (
                aisle_specifics[visit]
                + ":"
                + aisle_direction[visit]
                + ", "
                + aisle_location[visit]
            )

        items = items_by_location.get(visit, [])
        item_text = ", ".join(items)

        aisle_order.append(
            f"{aisle_description} [{item_text}]"
        )

    print(" -> ".join(aisle_order))

    # print("\nComplete path:")
    # print(" -> ".join(route))

    #print("\nTotal distance:", distance)
    #validate_graph(sign_graph)