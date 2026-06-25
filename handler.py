import runpod
import time
import base64
from io import BytesIO
import torch
from diffusers import FluxPipeline
import os

# Global variable to hold the model (load once)
pipe = None
HF_TOKEN = os.environ.get("HF_TOKEN")

def load_model():
    global pipe
    if pipe is None and HF_TOKEN is not None:
        print("Loading FLUX.1-dev model...")
        pipe = FluxPipeline.from_pretrained(
            "black-forest-labs/FLUX.1-dev",
            torch_dtype=torch.bfloat16,
            token=HF_TOKEN
        )
        # Move model to GPU if available
        device = "cuda" if torch.cuda.is_available() else "cpu"
        pipe.to(device)
        print("Model loaded!")
    elif pipe is None:
        print("HF_TOKEN not set. Model will not load.")

def handler(event):
    """
    Processes incoming requests to your Serverless endpoint.
    Expects: {"input": {"prompt": "your prompt", "seconds": 0}}
    Returns: Generated image as base64 or the prompt if model not loaded.
    """
    print("Worker Start")
    input_data = event['input']
    
    prompt = input_data.get('prompt')
    seconds = input_data.get('seconds', 0)
    
    print(f"Received prompt: {prompt}")
    print(f"Sleeping for {seconds} seconds...")
    
    # Simulate work (replace this with your model inference)
    time.sleep(seconds)
    
    # If we have a model and token, generate an image
    if pipe is not None and HF_TOKEN is not None and prompt:
        print("Generating image...")
        try:
            image = pipe(
                prompt,
                guidance_scale=3.5,
                num_inference_steps=50,
                width=1024,
                height=1024,
            ).images[0]
            
            # Convert to base64
            buffered = BytesIO()
            image.save(buffered, format="PNG")
            img_base64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
            
            return {
                "prompt": prompt,
                "image_base64": img_base64,
                "message": "Image generated successfully!"
            }
        except Exception as e:
            return {
                "error": str(e),
                "prompt": prompt
            }
    
    # Fallback: return just the prompt (for testing without model)
    return {
        "prompt": prompt,
        "message": "Model not loaded. Run with HF_TOKEN to generate images."
    }

# Start the Serverless function when the script is run
if __name__ == '__main__':
    # Load the model once at startup
    load_model()
    runpod.serverless.start({'handler': handler})