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