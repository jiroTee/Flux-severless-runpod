# Flux-severless-runpod
The obejective of this excercise is to evaluate my ability to use the run pod GPU platform to create a severless endpoint.



# RunPod Serverless Quickstart

## Project Structure
- handler.py – main entry point for serverless function
- requirements.txt – Python dependencies
- Dockerfile – container configuration
- test_input.json – sample test payload

## Setup
1. Build the container: docker build -t my-handler .
2. Test locally: docker run --rm -v $(pwd):/app my-handler
3. Deploy to RunPod: follow [RunPod Docs](https://docs.runpod.io)

## Dependencies
- runpod
- torch
- diffusers
- transformers



### Docker Image
docker.io/jirotee/serverless-flux:latest


### runpod id endpoint 
https://api.runpod.ai/v2/a0wsuu7ja0gy33/run


### Test Prompt
"A Nigerian woman walking through Warsaw Old Town wearing a colorful Ankara fashion gown with head gear, heels, and a woven coconut craft bag"
