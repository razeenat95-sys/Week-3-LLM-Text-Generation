import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

model_name = "gpt2"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

prompt = "The future of technology"

inputs = tokenizer(prompt, return_tensors="pt")

with torch.no_grad():
    outputs = model.generate(
        **inputs,
        max_new_tokens=30,
        do_sample=True,
        temperature=0.7,
        top_k=50
    )

generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)

print("TEXT GENERATION RESULT")
print("Prompt:", prompt)
print("Generated Text:")
print(generated_text)