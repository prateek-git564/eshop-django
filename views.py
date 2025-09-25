from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from streamlit import status
from django.urls import path
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Avg
from .models import Product, Review
from .models import Product, ProductImages, Review
from .serializers import ProductSerializer, ProductImagesSerializer
from .filters import ProductFilter
from django.db.models import Avg
from rest_framework.decorators import api_view


@api_view(['GET'])
def aa(request):
    return Response({'message': 'hello from GET'})


@api_view(['GET'])
def chani(request):
    queryset = Product.objects.all().order_by('id')
    filterset = ProductFilter(request.GET, queryset=queryset)
    queryset = filterset.qs

    paginator = PageNumberPagination()
    paginator.page_size = 1
    paginated_queryset = paginator.paginate_queryset(queryset, request)

    serializer = ProductSerializer(paginated_queryset, many=True)
    return paginator.get_paginated_response(serializer.data)


@api_view(['GET'])
def aaru(request, pk):
    product = get_object_or_404(Product, id=pk)
    serializer = ProductSerializer(product, many=False)
    return Response(serializer.data)


@api_view(['POST'])
def upload_product_images(request):
    data = request.data
    files = request.FILES.getlist('images')

    p = []
    for f in files:
        ima = ProductImages.objects.create(product = Product(data['Product']) , ima= f)
        p.append(ima)
    print(p)
    w = ProductImagesSerializer(p , many = True)

    print(p)

    return Response(w.data)

@api_view(['POST'])
def create_review(request, pk):
    user = request.user
    data = request.data
    product = get_object_or_404(Product, id=pk)

    # check if user already reviewed this product
    review = Review.objects.filter(product=product, user=user)

    # validate rating
    if int(data.get('rating', 0)) <= 0 or int(data.get('rating', 0)) > 5:
        return Response(
            {'error': 'Please select a rating between 1 and 5'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if review.exists():
        # update existing review
        review.update(
            rating=data['rating'],
            comment=data['comment']
        )
        message = 'Review Updated'
    else:
        # create new review
        Review.objects.create(
            user=user,
            product=product,
            rating=data['rating'],
            comment=data['comment']
        )
        message = 'Review Posted'

    # update product average rating
    rating = product.reviews.aggregate(avg_ratings=Avg('rating'))
    product.ratings = rating['avg_ratings']
    product.save()

    return Response({'detail': message})
