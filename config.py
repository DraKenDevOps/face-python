from dotenv import load_dotenv
import os

load_dotenv(override=True)
PWD = os.getenv("PWD") or os.getcwd()
MODE = os.getenv("MODE")
SERVICE_NAME = os.getenv("SERVICE_NAME") or "face-python"
HOST = os.getenv("HOST") or "0.0.0.0"
PORT = int(os.getenv("PORT") or "8000")
BASE_PATH = os.getenv("BASE_PATH") or "api"
TZ = os.getenv("TZ") or "Asia/Bangkok"