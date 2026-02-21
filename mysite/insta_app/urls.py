from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserViewSet,
    FollowViewSet,
    HashtagViewSet,
    PostViewSet,
    PostContentViewSet,
    CommentViewSet,
    PostLikeViewSet,
    CommentLikeViewSet,
    FavoriteViewSet,
    FavoriteItemViewSet,
 RegisterView, LoginView, LogoutView
)

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'follows', FollowViewSet)
router.register(r'hashtags', HashtagViewSet)
router.register(r'posts', PostViewSet)
router.register(r'post-contents', PostContentViewSet)
router.register(r'comments', CommentViewSet)
router.register(r'post-likes', PostLikeViewSet)
router.register(r'comment-likes', CommentLikeViewSet)
router.register(r'favorites', FavoriteViewSet)
router.register(r'favorite-items', FavoriteItemViewSet)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('', include(router.urls)),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

]