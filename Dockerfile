FROM debian:bookworm-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    python3 \
    python3-tk \
    && rm -rf /var/lib/apt/lists/*

COPY . .

CMD ["python3", "main.py"]
