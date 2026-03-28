from django.shortcuts import render
from blog.models import Post  # Импортируем модель из другого приложения

def index(request):
    """Главная страница с последними постами"""
    latest_posts = Post.objects.all().order_by('-created_at')[:5]
    return render(request, 'core/index.html', {'latest_posts': latest_posts})

def about(request):
    """Страница "О сайте" """
    return render(request, 'core/about.html')