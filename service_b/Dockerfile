# service_b/Dockerfile
# ---------------------------------------------------------
# Builds service_b image:
# - installs deps
# - generates gRPC code from proto (inside service_b/proto)
# - runs FastAPI on port 8002
# ---------------------------------------------------------

FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY service_b .

# Generate gRPC python files for service_b
RUN python -m grpc_tools.protoc -I./proto --python_out=. --grpc_python_out=. ./proto/user.proto

EXPOSE 8002

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8002"]
