from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Post


class PostListView(ListView):
    """Список всех постов"""
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 10  # Пагинация по 10 постов


class PostDetailView(DetailView):
    """Детальный просмотр поста"""
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'


class PostCreateView(CreateView):
    """Создание нового поста"""
    model = Post
    template_name = 'blog/post_form.html'
    fields = ['title', 'content', 'author']
    success_url = reverse_lazy('blog:post_list')

    def form_valid(self, form):
        messages.success(self.request, 'Post created successfully!')
        return super().form_valid(form)


class PostUpdateView(UpdateView):
    """Редактирование поста"""
    model = Post
    template_name = 'blog/post_form.html'
    fields = ['title', 'content', 'author']

    def get_success_url(self):
        messages.success(self.request, 'Post updated successfully!')
        return reverse_lazy('blog:post_detail', kwargs={'pk': self.object.pk})


class PostDeleteView(DeleteView):
    """Удаление поста"""
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('blog:post_list')

    def form_valid(self, form):
        messages.success(self.request, 'Post deleted successfully!')
        return super().form_valid(form)