import os
import django
import grpc

from concurrent import futures

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from GrpcApp.Generated import product_pb2_grpc
from GrpcApp.Services.ProductGrpcService import ProductGrpcService


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    product_pb2_grpc.add_ProductServiceServicer_to_server(
        ProductGrpcService(),
        server
    )

    server.add_insecure_port("[::]:50051")
    server.start()

    print("Servidor gRPC ejecutándose en el puerto 50051")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()