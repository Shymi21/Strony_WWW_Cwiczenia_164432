from posts.models import Post, Category, Topic, User
from posts.serializers import PostSerializer, CategorySerializer
from rest_framework.renderers import JSONRenderer
from rest_framework.parsers import JSONParser
from django.contrib.auth import get_user_model
import io
from collections import OrderedDict





User = get_user_model()

try:

    user = User.objects.first()

    if not user:
        user = User.objects.create_user(username='testuser', password='password')
    
    category, created_cat = Category.objects.get_or_create(name='Test Category')
    
    topic, created_top = Topic.objects.get_or_create(name='Test Topic', category=category)
    
    post = Post(title='Listing 2 Test', text='Wprowadzamy nowy wpis do bazy danych.', topic=topic, created_by=user)
    
    print(f"Utworzono Post ID: {post.id}")
    
except Exception as e:
    print(f"Błąd podczas tworzenia obiektów: {e}")


# PostSerializer (serializers.Serializer)


serializer = PostSerializer(post)
serializer.data
# output 
# {'id': 1, 'title': 'Listing 2 Test', 'text': 'Nowy wpis do bazy danych.', 'topic': 1, 'created_by': 1, 'slug': 'listing-2-test', 'created_at': '2025-11-13T20:25:26.543456Z', 'updated_at': '2025-11-13T20:25:26.543456Z'}

content = JSONRenderer().render(serializer.data)
content

# output
# b'{"id":1,"title":"Listing 2 Test","text":"Nowy wpis do bazy danych.","topic":1,"created_by":1,"slug":"listing-2-test","created_at":"2025-11-13T20:25:26.543456Z","updated_at":"2025-11-13T20:25:26.543456Z"}'


data_for_deserialization = {
    "title": "Zdeserializowany Post", 
    "text": "Tekst po deserializacji i walidacji.", 
    "topic": topic.id, 
    "created_by": user.id
}

# stream = io.BytesIO(content) 
# data = JSONParser().parse(stream) 
data = data_for_deserialization 

deserializer = PostSerializer(data=data)

deserializer.is_valid()
# output
# True

deserializer.validated_data
# output
# OrderedDict([('title', 'Zdeserializowany Post'), ('text', 'Tekst po deserializacji i walidacji.'), ('topic', <Topic: Test Topic>), ('created_by', <User: testuser>)])

new_deserialized_post = deserializer.save()
print(f"Utworzono nowy zdeserializowany Post ID: {new_deserialized_post.id}")

deserializer.data
# output
# {'id': 2, 'title': 'Zdeserializowany Post', 'text': 'Tekst po deserializacji i walidacji.', 'topic': 1, 'created_by': 1, 'slug': 'zdeserializowany-post', 'created_at': '2025-11-13T20:25:26.543456Z', 'updated_at': '2025-11-13T20:25:26.543456Z'}


# ModelSerializer (CategorySerializer) 

category_serializer = CategorySerializer(category)
category_serializer.data
# output
# {'id': 1, 'name': 'Test Category'}

repr(category_serializer)
# output
# <CategorySerializer>:
#     id = IntegerField(read_only=True)
#     name = CharField(max_length=60)