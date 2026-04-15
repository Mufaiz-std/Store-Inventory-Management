from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Products
from .serializers import ProductsSerializer




def product(request):
    return HttpResponse("Hello, this is the products page.")

# Create your views here.
@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def products_list(request):
    if request.method == 'GET':
        products = Products.objects.all()
        serializer = ProductsSerializer(products, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = ProductsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    elif request.method == 'PUT':
        product_id = request.data.get('id')
        try:
            product = Products.objects.get(id=product_id)
        except Products.DoesNotExist:
            return Response({'error': 'Product not found'}, status=404)
        
        serializer = ProductsSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    
    elif request.method == 'DELETE':
        product_id = request.data.get('id')
        try:
            product = Products.objects.get(id=product_id)
            product.delete()
            return Response(status=204)
        except Products.DoesNotExist:
            return Response({'error': 'Product not found'}, status=404)