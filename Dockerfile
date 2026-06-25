FROM python:3.10-slim

WORKDIR /

RUN pip install --no-cache-dir runpod torch diffusers transformers accelerate sentencepiece protobuf pillow

COPY handler.py /

CMD ["python3", "-u", "handler.py"]