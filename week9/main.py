from embeddings import cosine_similarity, get_embeddings
from search import semantic_search
 
print("--- ამოცანა 1 ---")
texts = [
    "headphones",
    "Large wireless headphones with strong noise cancelling. Great for travel.",
]
vectors = get_embeddings(texts)
 
for i in range(len(texts)):
    print("ტექსტი:", texts[i])
    print("ვექტორის სიგრძე:", len(vectors[i]))
    print("პირველი 5 რიცხვი:", vectors[i][:5])
 
# ორივე ვექტორის სიგრძე ერთნაირია, თუმცა ერთი ტექსტი მოკლეა, მეორე კი გრძელი.
 
print("--- ამოცანა 2 ---")
print("შემოწმება 1:", round(cosine_similarity([9, 2], [8, 1]), 3))  # 0.996
print("შემოწმება 2:", round(cosine_similarity([9, 2], [2, 9]), 3))  # 0.424
 
first_text = "cheap laptop"
other_texts = [
    "budget notebook computer",
    "wireless headphones",
    "it will rain tomorrow",
]
first_vector = get_embeddings([first_text])[0]
other_vectors = get_embeddings(other_texts)
 
for i in range(len(other_texts)):
    score = cosine_similarity(first_vector, other_vectors[i])
    print(f"{first_text} / {other_texts[i]}: {score:.3f}")
 
print("--- ამოცანა 3 ---")
while True:
    query = input("რას ეძებ? (ინგლისურად) ").strip()
 
    if query == "exit":
        break
    if query == "":
        continue
 
    for item in semantic_search(query):
        print(f"  {item['score']:.3f} {item['name']} ({item['price']} ლარი)")
 