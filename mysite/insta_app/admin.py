from django.contrib import admin
from .models import *

# 1. Сначала описываем Inlines (вспомогательные блоки)
class PostContentInline(admin.TabularInline):
    model = PostContent
    extra = 1

class PostLikeInline(admin.TabularInline):
    model = PostLike
    extra = 0

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0

class FavoriteItemInline(admin.TabularInline):
    model = FavoriteItem
    extra = 1

# 2. Теперь регистрируем основные модели с их инлайнами
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    inlines = [PostContentInline, PostLikeInline, CommentInline]

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    inlines = [FavoriteItemInline]

# 3. Все остальные модели регистрируем просто
admin.site.register(UserProfile)
admin.site.register(Hashtag)
admin.site.register(Follow)
admin.site.register(CommentLike)