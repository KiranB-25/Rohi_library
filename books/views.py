from django.shortcuts import get_object_or_404
from django.db.models import Sum

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Book
from .serializers import BookSerializer

@api_view(['GET','POST'])
def book_list(request):

    if request.method == 'GET':
        books = Book.objects.all()
        search_query = request.query_params.get('search')

        if search_query:
            books = books.filter(title__icontains=search_query)

        available = request.query_params.get('available')

        if available is not None:
            books = books.filter(is_available=available.lower() == 'true')

        serializer = BookSerializer(books, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == 'POST':
        serializer = BookSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == 'GET':
        serializer = BookSerializer(book)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == 'PUT':
        serializer = BookSerializer(book, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'PATCH':
        serializer = BookSerializer(book, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(
            serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        book.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
def book_stats(request):
    total_books = Book.objects.count()

    available_books = Book.objects.filter(is_available=True).count()
    unavailable_books = Book.objects.filter(is_available=False).count()
    total_quantity = Book.objects.aggregate(
        total = Sum('quantity')
        )['total'] or 0

    return Response({
        'total_books': total_books,
        'available_books': available_books,
        'unavailable_books': unavailable_books,
        'total_quantity' : total_quantity
    },status=status.HTTP_200_OK)