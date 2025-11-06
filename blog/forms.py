from django import forms
from .models import Comment, Post, Newsletter


class CommentForm(forms.ModelForm):
    """Formularz dodawania komentarza"""
    class Meta:
        model = Comment
        fields = ['name', 'email', 'body']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Twoje imię'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Twój email'
            }),
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Twój komentarz...'
            }),
        }
        labels = {
            'name': 'Imię',
            'email': 'Email',
            'body': 'Komentarz',
        }


class PostForm(forms.ModelForm):
    """Formularz dodawania/edycji posta"""
    class Meta:
        model = Post
        fields = ['title', 'category', 'icon', 'excerpt', 'content', 'status', 'published_at']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tytuł artykułu'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
            'icon': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '🔐',
                'maxlength': '2'
            }),
            'excerpt': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Krótki opis artykułu...'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 15,
                'placeholder': 'Treść artykułu...'
            }),
            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
            'published_at': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
        }
        labels = {
            'title': 'Tytuł',
            'category': 'Kategoria',
            'icon': 'Ikona (emoji)',
            'excerpt': 'Krótki opis',
            'content': 'Treść artykułu',
            'status': 'Status',
            'published_at': 'Data publikacji',
        }


class NewsletterForm(forms.ModelForm):
    """Formularz subskrypcji newsletter"""
    class Meta:
        model = Newsletter
        fields = ['email']
        widgets = {
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Twój email'
            }),
        }
        labels = {
            'email': '',
        }
