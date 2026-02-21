from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import *


from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = (
            'username',  # обязательно для AbstractUser
            'email',  # желательно
            'password',  # write_only
            'birth_date',
            'gender',
            'avatar',
            'bio',
            'phone_number',)
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

UserProfile = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    followers_count = serializers.SerializerMethodField()
    following_count = serializers.SerializerMethodField()
    posts_count = serializers.SerializerMethodField()

    class Meta:
        model = UserProfile
        fields = ['id','username','email','avatar','bio','is_official','followers_count','following_count','posts_count']

    def get_followers_count(self,obj):
        return obj.followers.count()
    def get_following_count(self,obj):
        return obj.following.count()
    def get_posts_count(self,obj):
        return obj.posts.count()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = UserProfile
        fields = ('username','email','password')
    def create(self, validated_data):
        return UserProfile.objects.create_user(**validated_data)

class FollowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Follow
        fields = ['id','follower','following']

class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hashtag
        fields = ['id','hashtag_name']

class PostContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = ['id','file']

class CommentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    replies = serializers.SerializerMethodField()
    likes_count = serializers.SerializerMethodField()
    class Meta:
        model = Comment
        fields = ['id','post','user','text','parent','created_date','replies','likes_count']
        read_only_fields = ('user',)
    def get_replies(self,obj):
        return CommentSerializer(obj.replies.all(), many=True).data
    def get_likes_count(self,obj):
        return obj.comment_likes.filter(like=True).count()

class PostLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = ['id','post','user','like']

class CommentLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommentLike
        fields = ['id','comment','user','like']

class PostSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    contents = PostContentSerializer(many=True, read_only=True)
    comments = serializers.SerializerMethodField()
    hashtags = HashtagSerializer(source='hashtag', many=True, read_only=True)
    likes_count = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = ['id','author','description','hashtags','music','tagged_users','created_date','contents','comments','likes_count']
        read_only_fields = ('author',)
    def get_comments(self,obj):
        root_comments = obj.comments.filter(parent=None)
        return CommentSerializer(root_comments, many=True).data
    def get_likes_count(self,obj):
        return obj.post_likes.filter(like=True).count()
    def create(self, validated_data):
        request = self.context.get('request')
        return Post.objects.create(author=request.user, description=validated_data.get('description'), music=validated_data.get('music'))

class FavoriteItemSerializer(serializers.ModelSerializer):
    post = PostSerializer(read_only=True)
    class Meta:
        model = FavoriteItem
        fields = ['id','post']

class FavoriteSerializer(serializers.ModelSerializer):
    items = FavoriteItemSerializer(many=True, read_only=True)
    class Meta:
        model = Favorite
        fields = ['id','user','items']