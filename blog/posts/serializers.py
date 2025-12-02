# posts/serializers.py

from rest_framework import serializers
from .models import Post, Topic, Category, User
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import date
import re

User = get_user_model()

class PostSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=150)
    text = serializers.CharField()

    topic = serializers.PrimaryKeyRelatedField(queryset=Topic.objects.all())
    created_by = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())

    slug = serializers.SlugField(max_length=150, read_only=True)
    created_at = serializers.DateTimeField(required=True)
    updated_at = serializers.DateTimeField(read_only=True)

    def validate_title(self, value):
        if not re.match(r'^[a-zA-ZąćęłńóśźżĄĆĘŁŃÓŚŹŻ\s]+$', value):
            raise serializers.ValidationError("Tytuł może zawierać tylko litery i spacje.")
        return value

    def validate_created_at(self, value):
        if value > timezone.now():
            raise serializers.ValidationError("Data dodania nie może być z przyszłości.")
        return value

    def create(self, validated_data):

        return Post.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.text = validated_data.get('text', instance.text)
        instance.topic = validated_data.get('topic', instance.topic)
        instance.created_by = validated_data.get('created_by', instance.created_by)


        instance.save()
        return instance

class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = ['id', 'name']


class TopicSerializer(serializers.ModelSerializer):

    category = CategorySerializer(read_only=True)

    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True
    )

    class Meta:
        model = Topic
        fields = ['id', 'name', 'created', 'category', 'category_id']
        read_only_fields = ['created', 'category']