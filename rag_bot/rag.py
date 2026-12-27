from documents import DOCUMENTS
from search import client, find_chunks
 
RULES = """შენ ხარ ტექნიკის მაღაზიის დამხმარე.
უპასუხე ქართულად, მოკლედ და გასაგებად.
გამოიყენე მხოლოდ მოცემული კონტექსტი (Context), სხვა არაფერი მოიგონო.
თუ პასუხი კონტექსტში არ არის, თქვი, რომ ეს ინფორმაცია მაღაზიის დოკუმენტებში არ არის, და წყარო აღარ მიუთითო.
თუ პასუხი კონტექსტშია, ბოლოს ახალ ხაზზე დაწერე იმ ნაჭრის წყარო, რომელიც გამოიყენე. მაგალითად: წყარო: Delivery"""
 
 
def split_text(text, size=60):
    # ამოცანა 1ა: აბრუნებს ტექსტის ნაჭრების სიას
    words = text.split()
    pieces = []
    for start in range(0, len(words), size):
        pieces.append(" ".join(words[start:start + size]))
    return pieces
 
 
def build_chunks():
    # ამოცანა 1ბ: აბრუნებს ხუთივე დოკუმენტის ნაჭრებს, თითოს თავისი წყაროთი
    chunks = []
    for document in DOCUMENTS:
        for piece in split_text(document["text"]):
            chunks.append({"source": document["title"], "text": piece})
    return chunks
 
 
def make_prompt(question, found):
    # ამოცანა 2: აბრუნებს ერთ ტექსტს, სადაც ნაჭრებიც არის და კითხვაც
    prompt = "Context:\n"
    for chunk in found:
        prompt += f"Source: {chunk['source']}\n{chunk['text']}\n\n"
    prompt += f"Question: {question}"
    return prompt
 
 
def answer(question, chunks):
    # ამოცანა 3: აბრუნებს GPT-ის პასუხს ნაპოვნი ნაჭრების მიხედვით
    found = find_chunks(question, chunks)
    response = client.responses.create(
        model="gpt-6.1-sol",
        instructions=RULES,
        input=make_prompt(question, found),
    )
    return response.output_text
 