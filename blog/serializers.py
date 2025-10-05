from rest_framework import serializers
from .models import Post, Comment, Category, Tag
from django.contrib.auth.models import User

class UserSmallSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id','username')

class CommentSerializer(serializers.ModelSerializer):
    author = UserSmallSerializer(read_only=True)
    class Meta:
        model = Comment
        fields = ('id','post','author','content','created_at')
        read_only_fields = ('id','author','created_at')

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id','name')

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ('id','name')

class PostSerializer(serializers.ModelSerializer):
    author = UserSmallSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    likes_count = serializers.IntegerField(source='likes.count', read_only=True)
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ('id','title','slug','author','content','excerpt','category','tags','created_at','updated_at','published','comments','likes_count')
        read_only_fields = ('id','author','created_at','updated_at','likes_count')
