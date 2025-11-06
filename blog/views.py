from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.utils import timezone
from .models import Post, Category, Comment, Newsletter
from .forms import CommentForm, PostForm, NewsletterForm


def home(request):
    """Strona główna z listą artykułów"""
    posts = Post.objects.filter(status='published').select_related('category', 'author')
    categories = Category.objects.all()

    category_slug = request.GET.get('category')
    if category_slug and category_slug != 'all':
        posts = posts.filter(category__slug=category_slug)

    search_query = request.GET.get('search')
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) |
            Q(excerpt__icontains=search_query) |
            Q(content__icontains=search_query)
        )

    context = {
        'posts': posts,
        'categories': categories,
        'selected_category': category_slug or 'all',
    }
    return render(request, 'blog/home.html', context)


def article_detail(request, slug):
    """Szczegóły artykułu"""
    post = get_object_or_404(Post, slug=slug, status='published')
    post.increment_views()

    comments = post.comments.filter(approved=True)

    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.save()
            messages.success(request, 'Dziękujemy za komentarz! Zostanie opublikowany po moderacji.')
            return redirect('blog:article_detail', slug=slug)
    else:
        comment_form = CommentForm()

    related_posts = Post.objects.filter(
        category=post.category,
        status='published'
    ).exclude(id=post.id)[:3]

    context = {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'related_posts': related_posts,
    }
    return render(request, 'blog/article_detail.html', context)


@login_required
def custom_admin_dashboard(request):
    """Custom admin dashboard - główny widok"""
    if not request.user.is_staff:
        messages.error(request, 'Nie masz uprawnień do tej strony.')
        return redirect('blog:home')

    total_posts = Post.objects.count()
    published_posts = Post.objects.filter(status='published').count()
    draft_posts = Post.objects.filter(status='draft').count()
    total_categories = Category.objects.count()
    total_comments = Comment.objects.count()
    pending_comments = Comment.objects.filter(approved=False).count()
    total_views = sum(post.views for post in Post.objects.all())
    newsletter_subscribers = Newsletter.objects.filter(active=True).count()

    recent_posts = Post.objects.all().order_by('-created_at')[:5]
    recent_comments = Comment.objects.all().order_by('-created_at')[:5]

    context = {
        'total_posts': total_posts,
        'published_posts': published_posts,
        'draft_posts': draft_posts,
        'total_categories': total_categories,
        'total_comments': total_comments,
        'pending_comments': pending_comments,
        'total_views': total_views,
        'newsletter_subscribers': newsletter_subscribers,
        'recent_posts': recent_posts,
        'recent_comments': recent_comments,
    }
    return render(request, 'blog/admin/dashboard.html', context)


@login_required
def admin_posts(request):
    """Zarządzanie postami"""
    if not request.user.is_staff:
        messages.error(request, 'Nie masz uprawnień do tej strony.')
        return redirect('blog:home')

    posts = Post.objects.all().select_related('category', 'author').order_by('-created_at')

    context = {
        'posts': posts,
    }
    return render(request, 'blog/admin/posts.html', context)


@login_required
def admin_categories(request):
    """Zarządzanie kategoriami"""
    if not request.user.is_staff:
        messages.error(request, 'Nie masz uprawnień do tej strony.')
        return redirect('blog:home')

    categories = Category.objects.annotate(post_count=Count('posts'))

    context = {
        'categories': categories,
    }
    return render(request, 'blog/admin/categories.html', context)


@login_required
def admin_comments(request):
    """Zarządzanie komentarzami"""
    if not request.user.is_staff:
        messages.error(request, 'Nie masz uprawnień do tej strony.')
        return redirect('blog:home')

    comments = Comment.objects.all().select_related('post').order_by('-created_at')

    if request.method == 'POST':
        action = request.POST.get('action')
        comment_id = request.POST.get('comment_id')

        if action == 'approve':
            comment = get_object_or_404(Comment, pk=comment_id)
            comment.approved = True
            comment.save()
            messages.success(request, 'Komentarz został zatwierdzony.')
        elif action == 'delete':
            comment = get_object_or_404(Comment, pk=comment_id)
            comment.delete()
            messages.success(request, 'Komentarz został usunięty.')

        return redirect('blog:admin_comments')

    context = {
        'comments': comments,
    }
    return render(request, 'blog/admin/comments.html', context)


@login_required
def add_post(request):
    """Dodawanie nowego posta"""
    if not request.user.is_staff:
        messages.error(request, 'Nie masz uprawnień do tej strony.')
        return redirect('blog:home')

    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            if post.status == 'published' and not post.published_at:
                post.published_at = timezone.now()
            post.save()
            messages.success(request, f'Post "{post.title}" został pomyślnie utworzony!')
            return redirect('blog:admin_posts')
    else:
        form = PostForm()

    context = {'form': form, 'action': 'Dodaj'}
    return render(request, 'blog/admin/post_form.html', context)


@login_required
def edit_post(request, pk):
    """Edycja posta"""
    if not request.user.is_staff:
        messages.error(request, 'Nie masz uprawnień do tej strony.')
        return redirect('blog:home')

    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            if post.status == 'published' and not post.published_at:
                post.published_at = timezone.now()
            post.save()
            messages.success(request, f'Post "{post.title}" został zaktualizowany!')
            return redirect('blog:admin_posts')
    else:
        form = PostForm(instance=post)

    context = {'form': form, 'post': post, 'action': 'Edytuj'}
    return render(request, 'blog/admin/post_form.html', context)


@login_required
def delete_post(request, pk):
    """Usuwanie posta"""
    if not request.user.is_staff:
        messages.error(request, 'Nie masz uprawnień do tej akcji.')
        return redirect('blog:home')

    post = get_object_or_404(Post, pk=pk)
    post_title = post.title
    post.delete()
    messages.success(request, f'Post "{post_title}" został usunięty.')
    return redirect('blog:admin_posts')


def newsletter_subscribe(request):
    """Subskrypcja newsletter"""
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Dziękujemy za subskrypcję!')
            except:
                messages.info(request, 'Ten email jest już zapisany do newslettera.')
        else:
            messages.error(request, 'Proszę podać poprawny adres email.')

    return redirect('blog:home')


def about(request):
    """Strona O nas"""
    return render(request, 'blog/about.html')


def contact(request):
    """Strona kontaktowa"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Tu możesz dodać wysyłanie emaila
        messages.success(request, f'Dziękujemy za wiadomość, {name}! Odpowiemy najszybciej jak to możliwe.')
        return redirect('blog:contact')

    return render(request, 'blog/contact.html')


def privacy(request):
    """Polityka prywatności"""
    return render(request, 'blog/privacy.html')


def terms(request):
    """Regulamin"""
    return render(request, 'blog/terms.html')
