# service_a/Dockerfile
# ---------------------------------------------------------
# Builds service_a image:
# 1) install dependencies
# 2) generate gRPC python files from proto
# 3) run FastAPI on port 8001 (gRPC runs on 50051 in thread)
# ---------------------------------------------------------

FROM python:3.11-slim

WORKDIR /app

# Copy dependencies file from project root
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy service_a source code into container
COPY service_a .

# Generate Python code from proto:
# creates user_pb2.py and user_pb2_grpc.py
RUN python -m grpc_tools.protoc -I./proto --python_out=. --grpc_python_out=. ./proto/user.proto

EXPOSE 8001
EXPOSE 50051

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
