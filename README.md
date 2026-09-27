# Text Generation Using GPT Model

## Introduction

This project demonstrates text generation using a pre-trained GPT-2 language model.

## Objective

The objective of this project is to generate text based on a given prompt and study how different generation settings affect the output.

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- GPT-2

## Methodology

1. Import the required Python libraries.
2. Load the pre-trained GPT-2 model.
3. Load the GPT-2 tokenizer.
4. Provide a text prompt.
5. Convert the prompt into tokens.
6. Generate new text using GPT-2.
7. Decode the generated tokens into readable text.
8. Test the model with multiple prompts.
9. Compare different temperature values.

## Experiments

### Multiple Prompts

The model was tested with different prompts such as:

- Artificial Intelligence is
- The future of technology
- Python programming is
- Machine learning can

### Temperature Experiment

The model was tested using temperatures:

- 0.3
- 0.7
- 1.0

Lower temperatures generally produce more predictable text, while higher temperatures can produce more varied text.

## Result

The GPT-2 model successfully generated text based on the provided prompts.

## Conclusion

This project demonstrates how a pre-trained GPT model can be used for text generation. The experiments also show that generation parameters such as temperature can influence the variety of generated text.