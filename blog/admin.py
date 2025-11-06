from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Post, Comment, Newsletter


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['icon_display', 'name', 'slug', 'get_post_count', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']

    def icon_display(self, obj):
        return format_html('<span style="font-size: 24px;">{}</span>', obj.icon)

    icon_display.short_description = 'Ikona'


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['icon_display', 'title', 'category', 'author', 'status', 'views', 'get_comment_count',
                    'published_at']
    list_filter = ['status', 'category', 'created_at', 'published_at']
    search_fields = ['title', 'excerpt', 'content']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_at'
    ordering = ['-published_at', '-created_at']

    fieldsets = (
        ('Podstawowe informacje', {
            'fields': ('title', 'slug', 'author', 'category', 'icon')
        }),
        ('Treść', {
            'fields': ('excerpt', 'content')
        }),
        ('Publikacja', {
            'fields': ('status', 'published_at')
        }),
        ('Statystyki', {
            'fields': ('views',),
            'classes': ('collapse',)
        }),
    )

    def icon_display(self, obj):
        return format_html('<span style="font-size: 24px;">{}</span>', obj.icon)

    icon_display.short_description = 'Ikona'

    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.author = request.user
        super().save_model(request, obj, form, change)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['name', 'post', 'created_at', 'approved']
    list_filter = ['approved', 'created_at']
    search_fields = ['name', 'email', 'body']
    actions = ['approve_comments']

    def approve_comments(self, request, queryset):
        queryset.update(approved=True)

    approve_comments.short_description = "Zatwierdź wybrane komentarze"


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ['email', 'subscribed_at', 'active']
    list_filter = ['active', 'subscribed_at']
    search_fields = ['email']
