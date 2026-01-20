# service_c/main.py
# ---------------------------------------------------------
# service_c: Recommendation Service (REST)
# service_b will call this service via REST/HTTP.
# ---------------------------------------------------------

from fastapi import FastAPI

app = FastAPI(title="service_c (Recommendation Service)")


@app.get("/health")
def health():
    # Health check endpoint
    return {"service": "service_c", "status": "ok"}


@app.get("/recommend/{user_id}")
def recommend(user_id: int):
    """
    Example recommendation logic (mock).
    In real systems, this might query DB or ML model.
    """
    if user_id % 2 == 0:
        return {"user_id": user_id, "recommendation": "Water plants at 6:00 AM"}
    return {"user_id": user_id, "recommendation": "Check soil moisture sensors"}
