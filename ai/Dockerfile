FROM python:3.12-slim
RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*
WORKDIR /app
RUN pip install fastapi uvicorn pytest httpx
COPY . .
CMD ["sh","-c","mkdir -p /media; test -f /media/demo.mp4 || ffmpeg -loglevel error -f lavfi -i testsrc2=size=640x360:rate=24 -t 20 -c:v libx264 -pix_fmt yuv420p /media/demo.mp4; uvicorn main:app --host 0.0.0.0 --port 8000"]
