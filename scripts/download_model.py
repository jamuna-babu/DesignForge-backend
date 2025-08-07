from diffusers import StableDiffusionPipeline
import torch

model_name = "mistral_model"
model_id = "mistralai/Mistral-7B-Instruct-v0.2"
base_path = "/home/d2c-gokulas/Documents/design-forge-models"

pipeline = StableDiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16,
    use_safetensors=True
)

file_path = f"{base_path}/{model_name}"
pipeline.save_pretrained(file_path)
print(f"Model downloaded and saved to {file_path}!")
