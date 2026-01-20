# service_b/main.py
# ---------------------------------------------------------
# service_b: API Gateway (REST)
# - Receives external REST requests
# - Calls service_a via gRPC
# - Calls service_c via REST
# - Aggregates responses and returns JSON
# ---------------------------------------------------------

from fastapi import FastAPI, HTTPException
import grpc
import requests

from grpc_client import get_user_from_service_a

app = FastAPI(title="service_b (API Gateway)")


@app.get("/health")
def health():
    return {"service": "service_b", "status": "ok"}


@app.get("/profile/{user_id}")
def profile(user_id: int):
    """
    Request Flow:
    1) client -> service_b (REST): GET /profile/{user_id}
    2) service_b -> service_a (gRPC): GetUser(user_id)
    3) service_b -> service_c (REST): GET /recommend/{user_id}
    4) service_b returns combined JSON
    """

    # 1) Call service_a via gRPC
    try:
        user = get_user_from_service_a(user_id)
    except grpc.RpcError as e:
        if e.code() == grpc.StatusCode.NOT_FOUND:
            raise HTTPException(status_code=404, detail="User not found (from gRPC)")
        raise HTTPException(status_code=500, detail=f"gRPC error: {e.details()}")

    # 2) Call service_c via REST
    try:
        rec = requests.get(f"http://service_c:8003/recommend/{user_id}", timeout=3).json()
    except Exception:
        raise HTTPException(status_code=500, detail="Failed to call service_c")

    # 3) Aggregate and return
    return {
        "user": {"id": user.user_id, "name": user.name, "email": user.email},
        "recommendation": rec,
    }
