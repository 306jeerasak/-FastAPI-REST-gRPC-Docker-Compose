# service_a/main.py
# ---------------------------------------------------------
# FastAPI app for service_a
# - REST endpoint: /health
# - Runs gRPC server in a background thread
# ---------------------------------------------------------

import threading
from fastapi import FastAPI

from grpc_server import serve_grpc

app = FastAPI(title="service_a (User Service)")


@app.get("/health")
def health():
    return {"service": "service_a", "status": "ok"}


# Run gRPC in background while FastAPI is running
# daemon=True means the thread will stop when the main app stops
threading.Thread(target=serve_grpc, daemon=True).start()
