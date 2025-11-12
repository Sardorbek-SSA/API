from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from .models import Author, Book
from .serializers import AuthorSerializer, BookSerializer

@api_view(['GET'])
def home(request):
    if request.method=='GET':
        authors = Author.objects.all()
        books = Book.objects.all()
        author_serializer = AuthorSerializer(authors, many=True)
        book_serializer = BookSerializer(books, many=True)
        return Response([author_serializer.data, book_serializer.data], status=status.HTTP_200_OK)
    
@api_view(['GET', 'POST'])
def author_view(request):
    if request.method=='GET':
        authors = Author.objects.all()
        author_serializer = AuthorSerializer(authors, many=True)
        return Response(author_serializer.data, status=status.HTTP_200_OK)
    
    if request.method=='POST':
        author_serializer = AuthorSerializer(data=request.data)
        if author_serializer.is_valid():
            author_serializer.save()
            return Response({'message':'New author created'}, status=status.HTTP_201_CREATED)
        return Response(author_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
def update(pk, instance, data, partial):
    author_serializer = AuthorSerializer(instance=instance, data=data, partial=partial)
        
    if author_serializer.is_valid():
        author_serializer.save()
        return Response(
            {
                'message':f'Author with id {pk} updated',
                'data':author_serializer.data,
            },
            status=status.HTTP_200_OK
        )
    
    return Response(author_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def author_actions(request, pk):
    try:
        author = Author.objects.get(pk=pk)
    except Author.DoesNotExist:
        return Response({'message':'Author with this id doesn\'t exists'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method=='GET':
        author_serializer = AuthorSerializer(author)
        return Response(author_serializer.data, status=status.HTTP_200_OK)
    
    if request.method=='PUT':
        return update(pk, author, request.data, partial=False)
    
    if request.method=='PATCH':
        return update(pk, author, request.data, partial=True)
    
    if request.method=='DELETE':
        author.delete()
        return Response({'message':f'Author with id {pk} deleted successfuly'}, status=status.HTTP_204_NO_CONTENT)
    
    
    
        
    
        