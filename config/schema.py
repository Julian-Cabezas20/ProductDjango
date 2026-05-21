import graphene

from GraphqlApp.Queries.ProductQuery import ProductQuery
from GraphqlApp.Mutations.ProductMutation import ProductMutation


class Query(ProductQuery, graphene.ObjectType):
    pass


class Mutation(ProductMutation, graphene.ObjectType):
    pass


schema = graphene.Schema(query=Query, mutation=Mutation)