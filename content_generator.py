from transformers import pipeline

# Load the model
generator = pipeline(
    "text-generation",
    model="gpt2"
)

def generate_content(prompt):

    result = generator(
        prompt,
        max_new_tokens=500,
        do_sample=True,
        temperature=0.8,
        top_k=50,
        top_p=0.95,
        repetition_penalty=1.2
    )

    generated_text = result[0]["generated_text"]

    # Remove the original prompt from output if present
    if generated_text.startswith(prompt):
        generated_text = generated_text[len(prompt):].strip()

    return generated_text