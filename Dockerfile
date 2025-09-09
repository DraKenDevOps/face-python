FROM python:3.13-slim
WORKDIR /app
RUN apt update -y
RUN apt install cmake -y
RUN rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
COPY . .
EXPOSE 9000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:9000", "main:app"]
