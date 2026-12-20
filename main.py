from transformers import pipeline

generator = pipeline('text-generation', model='distilgpt2')

result = generator(
        "Ai is the future because",
        max_length=50,
        num_return_sequences=1
    )

print(result)