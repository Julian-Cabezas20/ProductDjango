import grpc

from GrpcApp.Generated import product_pb2
from GrpcApp.Generated import product_pb2_grpc


def run():
    channel = grpc.insecure_channel("localhost:50051")
    stub = product_pb2_grpc.ProductServiceStub(channel)

    print("CREAR PRODUCTO")
    created = stub.CreateProduct(
        product_pb2.ProductRequest(
            nombre="Monitor Samsung",
            descripcion="Monitor 24 pulgadas",
            precio=750000
        )
    )
    print(created)

    print("CONSULTAR PRODUCTO")
    product = stub.GetProduct(
        product_pb2.ProductIdRequest(id=created.id)
    )
    print(product)

    print("LISTAR PRODUCTOS")
    products = stub.ListProducts(
        product_pb2.EmptyRequest()
    )
    print(products)

    print("ACTUALIZAR PRODUCTO")
    updated = stub.UpdateProduct(
        product_pb2.ProductRequest(
            id=created.id,
            nombre="Monitor Samsung actualizado",
            descripcion="Monitor 24 pulgadas Full HD",
            precio=820000
        )
    )
    print(updated)

    print("ELIMINAR PRODUCTO")
    deleted = stub.DeleteProduct(
        product_pb2.ProductIdRequest(id=created.id)
    )
    print(deleted)


if __name__ == "__main__":
    run()