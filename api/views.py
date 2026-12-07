from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from catalog.models import Product
from .serializers import ProductSerializer


@api_view(['GET', 'POST'])
def product_list(request):

    # GET: Retrieve all products
    if request.method == 'GET':

        products = (
            Product.objects
            .select_related('category')
            .prefetch_related('suppliers')
            .order_by('name')
        )

        serializer = ProductSerializer(products, many=True)

        return Response(serializer.data)

    # POST: Create a new product
    serializer = ProductSerializer(data=request.data)

    if serializer.is_valid():

        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def product_detail(request, pk):

    product = get_object_or_404(
        Product.objects
        .select_related('category')
        .prefetch_related('suppliers'),
        pk=pk
    )

    # GET: Retrieve one product
    if request.method == 'GET':

        serializer = ProductSerializer(product)

        return Response(serializer.data)

    # PUT: Update a product
    elif request.method == 'PUT':

        serializer = ProductSerializer(
            product,
            data=request.data
        )

    # PATCH: Partially update a product
    elif request.method == 'PATCH':

        serializer = ProductSerializer(
            product,
            data=request.data,
            partial=True
        )

    # Validate and save updates
    if request.method in ['PUT', 'PATCH']:

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE: Delete a product
    elif request.method == 'DELETE':

        product.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )