from django.contrib import admin
from .models import Post, Comment, Category, Tag, Like

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title','author','published','created_at')
    prepopulated_fields = {'slug': ('title',)}

admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Comment)
admin.site.register(Like)
