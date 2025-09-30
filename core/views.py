from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.conf import settings
from .models import Post, Category, Tag, Comment, Newsletter
from .forms import CommentForm, NewsletterForm


def post_list(request):
    """Display list of published blog posts"""
    posts = Post.objects.filter(status='published').select_related('author', 'category').prefetch_related('tags')
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) |
            Q(content__icontains=search_query) |
            Q(excerpt__icontains=search_query)
        )
    
    # Category filter
    category_slug = request.GET.get('category')
    if category_slug:
        posts = posts.filter(category__slug=category_slug)
    
    # Tag filter
    tag_slug = request.GET.get('tag')
    if tag_slug:
        posts = posts.filter(tags__slug=tag_slug)
    
    # Pagination
    paginator = Paginator(posts, settings.BLOG_POSTS_PER_PAGE)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get featured posts for sidebar
    featured_posts = Post.objects.filter(status='published', featured=True)[:3]
    
    # Get categories with post counts
    categories = Category.objects.annotate(post_count=Count('posts')).filter(post_count__gt=0)
    
    # Get popular tags
    popular_tags = Tag.objects.annotate(post_count=Count('posts')).filter(post_count__gt=0).order_by('-post_count')[:10]
    
    context = {
        'page_obj': page_obj,
        'featured_posts': featured_posts,
        'categories': categories,
        'popular_tags': popular_tags,
        'search_query': search_query,
        'newsletter_form': NewsletterForm(),
    }
    return render(request, 'core/post_list.html', context)


def post_detail(request, slug):
    """Display individual blog post"""
    post = get_object_or_404(Post, slug=slug, status='published')
    
    # Increment view count
    post.views += 1
    post.save(update_fields=['views'])
    
    # Get comments
    comments = post.comments.filter(active=True, parent=None).select_related('author')
    
    # Get related posts
    related_posts = post.get_related_posts()
    
    # Comment form
    comment_form = CommentForm()
    
    context = {
        'post': post,
        'comments': comments,
        'related_posts': related_posts,
        'comment_form': comment_form,
    }
    return render(request, 'core/post_detail.html', context)


def category_posts(request, slug):
    """Display posts from a specific category"""
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(category=category, status='published').select_related('author')
    
    paginator = Paginator(posts, settings.BLOG_POSTS_PER_PAGE)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'category': category,
        'page_obj': page_obj,
    }
    return render(request, 'core/category_posts.html', context)


def tag_posts(request, slug):
    """Display posts with a specific tag"""
    tag = get_object_or_404(Tag, slug=slug)
    posts = Post.objects.filter(tags=tag, status='published').select_related('author')
    
    paginator = Paginator(posts, settings.BLOG_POSTS_PER_PAGE)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'tag': tag,
        'page_obj': page_obj,
    }
    return render(request, 'core/tag_posts.html', context)


@require_POST
def add_comment(request, post_slug):
    """Add a comment to a blog post"""
    post = get_object_or_404(Post, slug=post_slug, status='published')
    
    if not settings.BLOG_ALLOW_COMMENTS:
        messages.error(request, 'Comments are currently disabled.')
        return redirect('core:post_detail', slug=post_slug)
    
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        
        if request.user.is_authenticated:
            comment.author = request.user
        else:
            # For anonymous comments, require name and email
            if not comment.name or not comment.email:
                messages.error(request, 'Name and email are required for anonymous comments.')
                return redirect('core:post_detail', slug=post_slug)
        
        comment.save()
        messages.success(request, 'Your comment has been added successfully!')
    else:
        messages.error(request, 'Please correct the errors in your comment.')
    
    return redirect('core:post_detail', slug=post_slug)


@require_POST
def newsletter_subscribe(request):
    """Handle newsletter subscription"""
    form = NewsletterForm(request.POST)
    
    if form.is_valid():
        email = form.cleaned_data['email']
        name = form.cleaned_data.get('name', '')
        
        newsletter, created = Newsletter.objects.get_or_create(
            email=email,
            defaults={'name': name, 'active': True}
        )
        
        if created:
            message = 'Thank you for subscribing to our newsletter!'
        else:
            if not newsletter.active:
                newsletter.active = True
                newsletter.save()
                message = 'Welcome back! Your subscription has been reactivated.'
            else:
                message = 'You are already subscribed to our newsletter.'
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True, 'message': message})
        else:
            messages.success(request, message)
    else:
        error_message = 'Please enter a valid email address.'
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': False, 'message': error_message})
        else:
            messages.error(request, error_message)
    
    return redirect('core:post_list')


def about(request):
    """About page"""
    return render(request, 'core/about.html')


def contact(request):
    """Contact page"""
    return render(request, 'core/contact.html')
