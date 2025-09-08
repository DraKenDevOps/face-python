import signal
import sys
import logging
from app import app
from config import HOST, PORT, SERVICE_NAME, MODE

def shutdown_handler(signum, frame):
    logging.info(
        f"{signal.Signals(signum).name} signal received", 
        extra={"service": SERVICE_NAME, "event": "shutdown"}
    )
    logging.info(
        "Closing servers", 
        extra={"service": SERVICE_NAME, "event": "shutdown"}
    )
    sys.exit(0)

signal.signal(signal.SIGINT, shutdown_handler)
signal.signal(signal.SIGTERM, shutdown_handler)

if __name__ == "__main__":
    # now = datetime.now()
    # formatted = now.strftime("%Y-%m-%d %H:%M:%S")
    logging.basicConfig(level=logging.INFO)
    app.run(host=HOST, port=PORT, debug=True)
    logging.info(
        "Server started "
        + str({"service":SERVICE_NAME,"mode":MODE,"host":HOST,"port": PORT})
    )