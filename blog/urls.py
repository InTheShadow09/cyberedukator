from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'blog'

urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('article/<slug:slug>/', views.article_detail, name='article_detail'),

    # Static pages
    path('o-nas/', views.about, name='about'),
    path('kontakt/', views.contact, name='contact'),
    path('polityka-prywatnosci/', views.privacy, name='privacy'),
    path('regulamin/', views.terms, name='terms'),

    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='blog/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='blog:home'), name='logout'),
    path('admin/logout/', auth_views.LogoutView.as_view(next_page='blog:home'), name='admin_logout'),

    # Custom Admin Panel
    path('admin/', views.custom_admin_dashboard, name='admin_dashboard'),
    path('admin/posts/', views.admin_posts, name='admin_posts'),
    path('admin/posts/add/', views.add_post, name='add_post'),
    path('admin/posts/edit/<int:pk>/', views.edit_post, name='edit_post'),
    path('admin/posts/delete/<int:pk>/', views.delete_post, name='delete_post'),
    path('admin/categories/', views.admin_categories, name='admin_categories'),
    path('admin/comments/', views.admin_comments, name='admin_comments'),

    # Newsletter
    path('newsletter/subscribe/', views.newsletter_subscribe, name='newsletter_subscribe'),
]
