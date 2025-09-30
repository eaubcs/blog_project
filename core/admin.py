from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Tag, Post, Comment, Newsletter


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'post_count', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    readonly_fields = ['created_at']

    def post_count(self, obj):
        return obj.posts.count()
    post_count.short_description = 'Posts'


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'post_count', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    readonly_fields = ['created_at']

    def post_count(self, obj):
        return obj.posts.count()
    post_count.short_description = 'Posts'


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    fields = ['author', 'name', 'content', 'active', 'created_at']
    readonly_fields = ['created_at']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'status', 'featured', 'views', 'created_at', 'published_at']
    list_filter = ['status', 'featured', 'category', 'created_at', 'published_at']
    search_fields = ['title', 'content', 'author__username']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    readonly_fields = ['views', 'created_at', 'updated_at', 'reading_time_display']
    inlines = [CommentInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'author', 'excerpt')
        }),
        ('Content', {
            'fields': ('content', 'featured_image')
        }),
        ('Categorization', {
            'fields': ('category', 'tags')
        }),
        ('Publishing', {
            'fields': ('status', 'featured', 'published_at')
        }),
        ('Statistics', {
            'fields': ('views', 'reading_time_display', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

    def reading_time_display(self, obj):
        return f"{obj.reading_time} min read"
    reading_time_display.short_description = 'Reading Time'

    def save_model(self, request, obj, form, change):
        if not change:  # If creating new post
            obj.author = request.user
        super().save_model(request, obj, form, change)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['get_author_name', 'post', 'content_preview', 'active', 'created_at']
    list_filter = ['active', 'created_at', 'post__category']
    search_fields = ['content', 'name', 'email', 'author__username']
    readonly_fields = ['created_at', 'updated_at']
    actions = ['make_active', 'make_inactive']

    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Content Preview'

    def make_active(self, request, queryset):
        queryset.update(active=True)
    make_active.short_description = 'Mark selected comments as active'

    def make_inactive(self, request, queryset):
        queryset.update(active=False)
    make_inactive.short_description = 'Mark selected comments as inactive'


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ['email', 'name', 'active', 'subscribed_at']
    list_filter = ['active', 'subscribed_at']
    search_fields = ['email', 'name']
    readonly_fields = ['subscribed_at']
    actions = ['make_active', 'make_inactive']

    def make_active(self, request, queryset):
        queryset.update(active=True)
    make_active.short_description = 'Activate selected subscriptions'

    def make_inactive(self, request, queryset):
        queryset.update(active=False)
    make_inactive.short_description = 'Deactivate selected subscriptions'


# Customize admin site header
admin.site.site_header = "Blog Administration"
admin.site.site_title = "Blog Admin"
admin.site.index_title = "Welcome to Blog Administration"
