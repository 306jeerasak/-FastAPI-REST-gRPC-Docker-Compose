# service_b/grpc_client.py
# ---------------------------------------------------------
# gRPC client for calling service_a (User Service)
# ---------------------------------------------------------

import grpc

import user_pb2
import user_pb2_grpc


def get_user_from_service_a(user_id: int):
    """
    Call service_a via gRPC:
    service_a:50051 (hostname from docker-compose)
    """
    with grpc.insecure_channel("service_a:50051") as channel:
        stub = user_pb2_grpc.UserServiceStub(channel)
        request = user_pb2.UserRequest(user_id=user_id)
        return stub.GetUser(request)
