from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.urls import reverse


class Category(models.Model):
    """Model kategorii artykułów"""
    name = models.CharField(max_length=100, unique=True, verbose_name="Nazwa")
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    icon = models.CharField(max_length=10, default="📝", verbose_name="Ikona (emoji)")
    description = models.TextField(blank=True, verbose_name="Opis")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Data utworzenia")

    class Meta:
        verbose_name = "Kategoria"
        verbose_name_plural = "Kategorie"
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    def get_post_count(self):
        return self.posts.filter(status='published').count()


class Post(models.Model):
    """Model posta blogowego"""
    STATUS_CHOICES = [
        ('draft', 'Szkic'),
        ('published', 'Opublikowany'),
    ]

    title = models.CharField(max_length=200, verbose_name="Tytuł")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts', verbose_name="Autor")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='posts', verbose_name="Kategoria")
    icon = models.CharField(max_length=10, default="📝", verbose_name="Ikona (emoji)")
    excerpt = models.TextField(max_length=300, verbose_name="Krótki opis")
    content = models.TextField(verbose_name="Treść")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft', verbose_name="Status")
    views = models.IntegerField(default=0, verbose_name="Odsłony")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Data utworzenia")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Data aktualizacji")
    published_at = models.DateTimeField(null=True, blank=True, verbose_name="Data publikacji")

    class Meta:
        verbose_name = "Post"
        verbose_name_plural = "Posty"
        ordering = ['-published_at', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog:article_detail', kwargs={'slug': self.slug})

    def increment_views(self):
        self.views += 1
        self.save(update_fields=['views'])

    def get_comment_count(self):
        return self.comments.filter(approved=True).count()


class Comment(models.Model):
    """Model komentarza"""
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments', verbose_name="Post")
    name = models.CharField(max_length=100, verbose_name="Imię")
    email = models.EmailField(verbose_name="Email")
    body = models.TextField(verbose_name="Treść komentarza")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Data utworzenia")
    approved = models.BooleanField(default=False, verbose_name="Zatwierdzony")

    class Meta:
        verbose_name = "Komentarz"
        verbose_name_plural = "Komentarze"
        ordering = ['-created_at']

    def __str__(self):
        return f'Komentarz od {self.name} do {self.post.title}'


class Newsletter(models.Model):
    """Model subskrypcji newsletter"""
    email = models.EmailField(unique=True, verbose_name="Email")
    subscribed_at = models.DateTimeField(auto_now_add=True, verbose_name="Data subskrypcji")
    active = models.BooleanField(default=True, verbose_name="Aktywny")

    class Meta:
        verbose_name = "Subskrypcja newsletter"
        verbose_name_plural = "Subskrypcje newsletter"
        ordering = ['-subscribed_at']

    def __str__(self):
        return self.email
