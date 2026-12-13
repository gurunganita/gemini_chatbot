from config import MODEL,client

interaction = client.interactions.create(
    model=MODEL,
    input=input(f"Ask any question in your mind? ")
)
print(interaction.output_text)
print(interaction.id)
print(interaction.status)
