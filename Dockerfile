# For more information, please refer to https://aka.ms/vscode-docker-python
FROM python:3.12-slim
WORKDIR /app

# RUN sudo apt update
# RUN sudo apt install cmake -y
RUN apt update
RUN apt install cmake make -y

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 9000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:9000", "main:app"]
