# service_a/grpc_server.py
# ---------------------------------------------------------
# gRPC server for UserService
# - Uses a mock database (Dictionary)
# - Exposes GetUser RPC
# ---------------------------------------------------------

from concurrent import futures
import grpc

# These files are generated from .proto during Docker build:
# - user_pb2.py
# - user_pb2_grpc.py
import user_pb2
import user_pb2_grpc


# Mock database (Dictionary)
MOCK_DB = {
    1: {"name": "Alice", "email": "alice@example.com"},
    2: {"name": "Bob", "email": "bob@example.com"},
    3: {"name": "Charlie", "email": "charlie@example.com"},
}


class UserServiceServicer(user_pb2_grpc.UserServiceServicer):
    """
    Implement RPC methods defined in user.proto
    """

    def GetUser(self, request, context):
        # request.user_id is from UserRequest message
        uid = request.user_id

        # If not found -> return gRPC NOT_FOUND error
        if uid not in MOCK_DB:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("User not found")
            return user_pb2.UserReply()  # empty reply

        data = MOCK_DB[uid]
        return user_pb2.UserReply(
            user_id=uid,
            name=data["name"],
            email=data["email"],
        )


def serve_grpc():
    """
    Start gRPC server on port 50051
    """
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserServiceServicer(), server)
    server.add_insecure_port("[::]:50051")

    print("✅ [service_a] gRPC server running on port 50051")
    server.start()
    server.wait_for_termination()
