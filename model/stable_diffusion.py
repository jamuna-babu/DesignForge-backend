from diffusers import StableDiffusionPipeline
import torch
import json

from utils import common

# load config
config = {}
with open('config.json', 'r') as fp:
    config = json.load(fp)

def generate_image_from_prompt(prompt):
  # Load the saved model directory
  pipe = StableDiffusionPipeline.from_pretrained(
      config["stable_diffusion"]["path"], 
      torch_dtype=torch.float16  # or use torch.float32 if needed
  )
  pipe = pipe.to("cuda")
  
  # Generate an image
  image = pipe(prompt).images[0]
  image.save("output.png")

