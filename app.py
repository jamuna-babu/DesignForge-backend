from flask import Flask, request
from diffusers import StableDiffusionPipeline
import torch
import json

from utils.common import convert_to_base64

# load config
config = {}
with open('config.json', 'r') as fp:
    config = json.load(fp)

# TODO: Create classes for each model
# Load the saved model directory
stable_diffusion_pipe = StableDiffusionPipeline.from_pretrained(
    config["stable_diffusion"]["path"], 
    torch_dtype=torch.float16  # or use torch.float32 if needed
)
stable_diffusion_pipe = stable_diffusion_pipe.to("cuda")

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/stable_diffusion/generate', methods=['POST'])
def generate_image_from_prompt():
  # TODO: payload validation
  payload = request.json
  prompt = payload["prompt"]
  # TODO: load models during server-start 
  # Generate an image
  image = stable_diffusion_pipe(prompt).images[0]
  return { "image": convert_to_base64(image) }

if __name__ == '__main__':
    app.run(debug=True)
