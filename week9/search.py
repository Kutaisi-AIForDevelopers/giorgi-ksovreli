import json
import os
 
from embeddings import cosine_similarity, get_embeddings
from products import PRODUCTS
 
 
def build_index():
    # ამოცანა 3ა: აბრუნებს ლექსიკონს {პროდუქტის ID: ვექტორი}
    texts = []
    for product in PRODUCTS:
        texts.append(product["name"] + ". " + product["description"])
 
    vectors = get_embeddings(texts)
 
    index = {}
    for i in range(len(PRODUCTS)):
        product_id = PRODUCTS[i]["id"]
        index[product_id] = vectors[i]
    return index
 
 
def load_index():
    # მზა ფუნქცია: ვექტორებს ერთხელ ქმნის და vectors.json-ში ინახავს
    if os.path.exists("vectors.json"):
        with open("vectors.json", encoding="utf-8") as file:
            return json.load(file)
 
    index = build_index()
    if index:
        with open("vectors.json", "w", encoding="utf-8") as file:
            json.dump(index, file)
    return index
 
 
def get_score(item):
    return item["score"]
 
 
def semantic_search(query, limit=3):
    # ამოცანა 3ბ: აბრუნებს კითხვასთან ყველაზე ახლო პროდუქტებს
    index = load_index()
    query_vector = get_embeddings([query])[0]
 
    results = []
    for product in PRODUCTS:
        score = cosine_similarity(query_vector, index[product["id"]])
        results.append({
            "name": product["name"],
            "price": product["price"],
            "score": score,
        })
 
    results.sort(key=get_score, reverse=True)
    return results[:limit]
 