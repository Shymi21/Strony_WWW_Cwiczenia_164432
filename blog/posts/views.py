from django.shortcuts import render
# posts/views.py

from rest_framework import status
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.response import Response
from .models import Category, Topic, Post
from .serializers import CategorySerializer, TopicSerializer, PostSerializer
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from django.contrib.auth.decorators import permission_required
from django.http import HttpResponse

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_posts(request):
    if request.method == 'GET':
        posts = Post.objects.filter(created_by=request.user)
        serializer = PostSerializer(posts, many=True)

        return Response(serializer.data)

    return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def category_list_create(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def category_detail_update_delete(request, pk):

    category = get_object_or_404(Category, pk=pk)

    if request.method == 'GET':
        serializer = CategorySerializer(category)
        return Response(serializer.data)

    elif request.method == 'PUT':

        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def topic_list_create(request):
    if request.method == 'GET':
        topics = Topic.objects.all()
        serializer = TopicSerializer(topics, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TopicSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def topic_detail_update_delete(request, pk):
    topic = get_object_or_404(Topic, pk=pk)

    if request.method == 'GET':
        serializer = TopicSerializer(topic)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = TopicSerializer(topic, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        topic.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def post_list_create(request):
    if request.method == 'GET':
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def post_detail_update(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'GET':
        serializer = PostSerializer(post)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = PostSerializer(post, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'DELETE':
        if post.created_by != request.user:
            return Response(
                {"detail": "Brak uprawnień. Możesz usunąć tylko własne posty."},
                status=status.HTTP_403_FORBIDDEN
            )

        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def category_search(request):
    search_query = request.query_params.get('name', None)
    if search_query:
        categories = Category.objects.filter(name__icontains=search_query)
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)
    return Response({"detail": "Wymagany parametr 'name' do wyszukiwania."}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def topic_search(request):
    search_query = request.query_params.get('name', None)
    if search_query:
        topics = Topic.objects.filter(name__icontains=search_query)
        serializer = TopicSerializer(topics, many=True)
        return Response(serializer.data)
    return Response({"detail": "Wymagany parametr 'name' do wyszukiwania."}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def category_topics(request, category_pk):
    if request.method == 'GET':
        try:
            category = Category.objects.get(pk=category_pk)
        except Category.DoesNotExist:
            return Response(
                {"detail": f"Kategoria o id {category_pk} nie istnieje."},
                status=status.HTTP_404_NOT_FOUND
            )

        topics = Topic.objects.filter(category=category)
        serializer = TopicSerializer(topics, many=True)

        return Response(serializer.data)


@permission_required('posts.view_category', raise_exception=True)
def category_detail_standard(request, pk):
    category = get_object_or_404(Category, pk=pk)

    return HttpResponse(
        f"<h2>Szczegóły Kategorii (ID: {pk})</h2>"
        f"Nazwa: <b>{category.name}</b><br>"
        f"Opis: {category.description}"
    )
