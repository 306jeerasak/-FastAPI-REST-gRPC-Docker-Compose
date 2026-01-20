Project: Jerasak_316

1) Project Tree
Jerasak_316/
├─ requirements.txt
├─ docker-compose.yml
├─ readme.txt
├─ service_a/
│  ├─ Dockerfile
│  ├─ grpc_server.py
│  ├─ main.py
│  └─ proto/user.proto
├─ service_b/
│  ├─ Dockerfile
│  ├─ grpc_client.py
│  ├─ main.py
│  └─ proto/user.proto
└─ service_c/
   ├─ Dockerfile
   └─ main.py

2) How to Run
docker compose up --build

3) Ports
service_a REST: http://localhost:8001/health
service_a gRPC: localhost:50051
service_b REST: http://localhost:8002/health
service_c REST: http://localhost:8003/health

4) Request/Response Flow (IMPORTANT)
External client request:
GET http://localhost:8002/profile/{user_id}

Internal communication:
- service_b -> service_a via gRPC:
  GetUser(UserRequest{user_id}) -> UserReply

- service_b -> service_c via REST:
  GET http://service_c:8003/recommend/{user_id}

Final response from service_b:
{
  "user": { "id": 1, "name": "...", "email": "..." },
  "recommendation": { "user_id": 1, "recommendation": "..." }
}

Example:
GET http://localhost:8002/profile/1

If user not found:
GET http://localhost:8002/profile/999
-> HTTP 404 (mapped from gRPC NOT_FOUND)

5) GitHub Link
<put your GitHub repository link here>
