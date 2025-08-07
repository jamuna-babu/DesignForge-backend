from diffusers import StableDiffusionPipeline
import torch

# Load the saved model directory
pipe = StableDiffusionPipeline.from_pretrained(
    "/home/d2c-gokulas/Documents/stable-diffusion-v1-5/", 
    torch_dtype=torch.float16  # or use torch.float32 if needed
)
pipe = pipe.to("cuda")

# Generate an image
prompt = "Generate a banner for Diwali offer"
image = pipe(prompt).images[0]
image.save("output.png")

