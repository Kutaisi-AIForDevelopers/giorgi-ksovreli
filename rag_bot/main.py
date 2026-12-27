from documents import DOCUMENTS
from rag import answer, build_chunks, make_prompt, split_text
from search import find_chunks
 
# აქ გამოსცადე შენი ფუნქციები
 
print("--- ამოცანა 1 ---")
print(split_text("a b c d e f g h", size=3))  # ["a b c", "d e f", "g h"]
 
chunks = build_chunks()  # ერთხელ, ციკლამდე
print("დოკუმენტები:", len(DOCUMENTS))  # 5
print("ნაჭრები:", len(chunks))  # 10
print(chunks[0])
print(chunks[1])
 
print("--- ამოცანა 2 ---")
example = [
    {"source": "Delivery", "text": "We do not deliver on Sundays."},
    {"source": "Returns", "text": "Gift cards cannot be returned."},
]
print(make_prompt("Do you deliver on Sundays?", example))
 
print("--- ნამდვილი ძიება ---")
found = find_chunks("I opened my headphones. Can I return them?", chunks)
for chunk in found:
    print(f"{chunk['score']:.3f} {chunk['source']}: {chunk['text'][:50]}...")
 
print("--- ამოცანა 3 ---")
while True:
    question = input("კითხვა (ინგლისურად, გასასვლელად exit): ").strip()
 
    if question == "exit":
        break
    if question == "":
        continue
 
    print(answer(question, chunks))
    print()
 