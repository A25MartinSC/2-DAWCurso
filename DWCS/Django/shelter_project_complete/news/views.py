from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from .forms import PostForm
from django.contrib.auth.decorators import login_required

def all_posts(request):
  posts = Post.objects.order_by('-date')
  return render(request, 'news/all_posts.html', {'posts': posts})

def detail(request, post_id):
  post = get_object_or_404(Post, pk=post_id)
  return render(request, 'news/detail.html', {'post': post})

@login_required
def create_post(request):
  if request.method == 'GET':
    return render(request, 'news/create_post.html', {'form':PostForm(), 'title': 'Add a new post'})
  else:
    try:
      form = PostForm(request.POST, request.FILES)
      newpost = form.save(commit=False)
      newpost.user = request.user
      newpost.save()
      return redirect('home')
    except ValueError:
      return render(request, 'news/create_post.html', {'form': PostForm(), 'error':'Bad info'})


@login_required
def edit_post(request, post_id ):
  post = get_object_or_404(Post, pk=post_id)
  if request.method == 'GET':
   form = PostForm(instance=post)
   return render(request, 'news/edit_post.html', {'post':post, 'form':form})
  else:
    try:
      form = PostForm(request.POST, request.FILES, instance=post) 
      form.save()
      return redirect('home')
    except ValueError:
      return render(request, 'news/edit_post.html', {'post':post, 'form':form, 'error':'Bad info'})

@login_required
def delete_post(request, post_id ):
  post = get_object_or_404(Post, pk=post_id)
  if request.method == 'POST':
    post.delete()
    return redirect('news:all_posts')