from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from core.models import Category, Tag, Post, Comment
import random


class Command(BaseCommand):
    help = 'Create sample data for the blog'

    def add_arguments(self, parser):
        parser.add_argument(
            '--posts',
            type=int,
            default=10,
            help='Number of sample posts to create (default: 10)'
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Creating sample data...'))

        # Create or get admin user
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@blog.com',
                'first_name': 'Blog',
                'last_name': 'Administrator',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write(f'Created admin user: admin/admin123')

        # Create sample categories
        categories_data = [
            ('Technology', 'Latest trends and insights in technology'),
            ('Programming', 'Coding tutorials and programming tips'),
            ('Web Development', 'Frontend and backend development guides'),
            ('Design', 'UI/UX design principles and trends'),
            ('Business', 'Business strategies and entrepreneurship'),
        ]

        categories = []
        for name, description in categories_data:
            category, created = Category.objects.get_or_create(
                name=name,
                defaults={'description': description}
            )
            categories.append(category)
            if created:
                self.stdout.write(f'Created category: {name}')

        # Create sample tags
        tags_data = [
            'django', 'python', 'javascript', 'react', 'vue', 'css', 'html',
            'tailwind', 'bootstrap', 'api', 'database', 'postgresql', 'mysql',
            'tutorial', 'guide', 'tips', 'best-practices', 'performance',
            'security', 'testing', 'deployment', 'devops', 'git', 'github'
        ]

        tags = []
        for tag_name in tags_data:
            tag, created = Tag.objects.get_or_create(name=tag_name)
            tags.append(tag)
            if created:
                self.stdout.write(f'Created tag: {tag_name}')

        # Sample post content
        sample_posts = [
            {
                'title': 'Getting Started with Django Web Development',
                'content': '''Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. Built by experienced developers, it takes care of much of the hassle of web development, so you can focus on writing your app without needing to reinvent the wheel.

## Why Choose Django?

Django follows the "batteries included" philosophy, providing almost everything developers might want to do "out of the box." This means you don't have to spend time configuring basic functionality.

### Key Features

1. **Fast Development**: Django was designed to help developers take applications from concept to completion as quickly as possible.
2. **Security**: Django takes security seriously and helps developers avoid many common security mistakes.
3. **Scalable**: Some of the busiest sites on the web leverage Django's ability to quickly and flexibly scale.

## Getting Started

To start with Django, you'll need Python installed on your system. Then you can install Django using pip:

```bash
pip install django
```

Once installed, you can create a new Django project:

```bash
django-admin startproject myproject
```

This creates a new Django project with all the necessary files and directories to get you started.

## Conclusion

Django is an excellent choice for web development, offering a robust framework that can handle projects of any size. Whether you're building a simple blog or a complex web application, Django provides the tools you need to succeed.''',
                'excerpt': 'Learn the basics of Django web development and why it\'s a great choice for your next web project.',
                'category': 'Programming',
                'tags': ['django', 'python', 'web-development', 'tutorial']
            },
            {
                'title': 'Modern CSS Techniques with Tailwind CSS',
                'content': '''Tailwind CSS is a utility-first CSS framework that provides low-level utility classes to build custom designs without writing CSS. Instead of opinionated predesigned components, Tailwind provides building blocks to create unique designs.

## What Makes Tailwind Different?

Unlike traditional CSS frameworks like Bootstrap, Tailwind doesn't provide pre-built components. Instead, it gives you utility classes that you can combine to create any design.

### Benefits of Utility-First CSS

1. **Faster Development**: No need to write custom CSS for most designs
2. **Consistent Design**: Built-in design system ensures consistency
3. **Responsive by Default**: Easy responsive design with built-in breakpoints
4. **Customizable**: Easily customize colors, spacing, and other design tokens

## Example Usage

Here's how you might create a card component with Tailwind:

```html
<div class="bg-white rounded-lg shadow-md p-6">
  <h2 class="text-xl font-bold mb-4">Card Title</h2>
  <p class="text-gray-600">Card content goes here...</p>
  <button class="mt-4 bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600">
    Learn More
  </button>
</div>
```

## Best Practices

- Use Tailwind's design system for consistent spacing and colors
- Leverage responsive utilities for mobile-first design
- Extract common patterns into components
- Use Tailwind's purge feature to keep file sizes small

Tailwind CSS revolutionizes how we think about CSS, making it faster and more enjoyable to style web applications.''',
                'excerpt': 'Discover how Tailwind CSS can speed up your development workflow with utility-first CSS.',
                'category': 'Design',
                'tags': ['css', 'tailwind', 'web-development', 'design']
            },
            {
                'title': 'Building RESTful APIs with Django REST Framework',
                'content': '''Django REST Framework (DRF) is a powerful toolkit for building Web APIs in Django. It provides a set of tools and libraries that make it easy to build robust, scalable APIs.

## Why Use Django REST Framework?

DRF builds on top of Django's strengths and adds powerful features specifically for API development:

- **Serialization**: Convert Django models to JSON and vice versa
- **Authentication**: Multiple authentication methods out of the box
- **Permissions**: Fine-grained permission system
- **Viewsets**: Powerful class-based views for APIs
- **Browsable API**: Automatic API documentation and testing interface

## Creating Your First API

Let's create a simple API for a blog post model:

```python
# serializers.py
from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'created_at']

# views.py
from rest_framework import viewsets
from .models import Post
from .serializers import PostSerializer

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
```

## API Best Practices

1. **Consistent Naming**: Use consistent naming conventions for endpoints
2. **Proper HTTP Methods**: Use GET, POST, PUT, DELETE appropriately
3. **Status Codes**: Return appropriate HTTP status codes
4. **Pagination**: Implement pagination for large datasets
5. **Versioning**: Plan for API versioning from the start

## Authentication and Permissions

DRF provides several authentication methods:

- Session Authentication
- Token Authentication
- JWT Authentication
- OAuth2

Choose the method that best fits your application's needs.

Building APIs with Django REST Framework is straightforward and powerful, making it an excellent choice for modern web applications.''',
                'excerpt': 'Learn how to build robust RESTful APIs using Django REST Framework with best practices and examples.',
                'category': 'Programming',
                'tags': ['django', 'api', 'rest', 'python', 'backend']
            },
            {
                'title': 'JavaScript ES6+ Features Every Developer Should Know',
                'content': '''JavaScript has evolved significantly with ES6 (ES2015) and subsequent versions. These modern features make JavaScript more powerful and enjoyable to work with.

## Essential ES6+ Features

### 1. Arrow Functions

Arrow functions provide a more concise syntax for writing functions:

```javascript
// Traditional function
function add(a, b) {
  return a + b;
}

// Arrow function
const add = (a, b) => a + b;
```

### 2. Template Literals

Template literals make string interpolation much easier:

```javascript
const name = 'John';
const age = 30;

// Old way
const message = 'Hello, my name is ' + name + ' and I am ' + age + ' years old.';

// Template literals
const message = `Hello, my name is ${name} and I am ${age} years old.`;
```

### 3. Destructuring Assignment

Destructuring allows you to extract values from arrays and objects:

```javascript
// Array destructuring
const [first, second] = ['apple', 'banana'];

// Object destructuring
const {name, age} = {name: 'John', age: 30};
```

### 4. Async/Await

Async/await makes working with promises much cleaner:

```javascript
// Using promises
fetch('/api/data')
  .then(response => response.json())
  .then(data => console.log(data));

// Using async/await
async function fetchData() {
  const response = await fetch('/api/data');
  const data = await response.json();
  console.log(data);
}
```

## Modern JavaScript Best Practices

1. **Use const and let**: Avoid var in favor of const and let
2. **Embrace functional programming**: Use map, filter, reduce
3. **Use modules**: Organize code with ES6 modules
4. **Handle errors properly**: Always handle promise rejections
5. **Use modern syntax**: Take advantage of new language features

These ES6+ features make JavaScript more expressive and help you write cleaner, more maintainable code.''',
                'excerpt': 'Explore essential ES6+ JavaScript features that will make you a more effective developer.',
                'category': 'Programming',
                'tags': ['javascript', 'es6', 'frontend', 'programming']
            },
            {
                'title': 'Responsive Web Design Best Practices',
                'content': '''Responsive web design ensures that your website looks and works great on all devices, from desktop computers to mobile phones. Here are the best practices for creating responsive websites.

## Mobile-First Approach

Start designing for mobile devices first, then enhance for larger screens:

```css
/* Mobile styles (default) */
.container {
  padding: 1rem;
}

/* Tablet and up */
@media (min-width: 768px) {
  .container {
    padding: 2rem;
  }
}

/* Desktop and up */
@media (min-width: 1024px) {
  .container {
    padding: 3rem;
  }
}
```

## Flexible Grid Systems

Use CSS Grid or Flexbox for flexible layouts:

```css
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1rem;
}

.flex {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}
```

## Responsive Images

Make images responsive with CSS:

```css
img {
  max-width: 100%;
  height: auto;
}
```

Use the `picture` element for art direction:

```html
<picture>
  <source media="(min-width: 768px)" srcset="desktop-image.jpg">
  <source media="(min-width: 480px)" srcset="tablet-image.jpg">
  <img src="mobile-image.jpg" alt="Description">
</picture>
```

## Typography

Use relative units for scalable typography:

```css
body {
  font-size: 16px; /* Base font size */
}

h1 {
  font-size: 2rem; /* 32px */
}

h2 {
  font-size: 1.5rem; /* 24px */
}
```

## Testing Responsive Design

1. **Use browser dev tools**: Test different screen sizes
2. **Test on real devices**: Nothing beats testing on actual devices
3. **Use online tools**: Services like BrowserStack for cross-device testing
4. **Check performance**: Ensure fast loading on mobile networks

## Common Breakpoints

Standard breakpoints for responsive design:

- Mobile: 320px - 768px
- Tablet: 768px - 1024px
- Desktop: 1024px and up

Remember, these are guidelines. Choose breakpoints based on your content and design needs.

Responsive design is essential in today's multi-device world. Following these practices will ensure your website provides a great user experience across all devices.''',
                'excerpt': 'Master responsive web design with these essential best practices and techniques.',
                'category': 'Design',
                'tags': ['css', 'responsive', 'web-development', 'mobile']
            }
        ]

        # Create sample posts
        posts_to_create = min(options['posts'], len(sample_posts))
        
        for i in range(posts_to_create):
            post_data = sample_posts[i % len(sample_posts)]
            
            # Get or create the category
            category = Category.objects.get(name=post_data['category'])
            
            # Create the post
            post, created = Post.objects.get_or_create(
                title=post_data['title'],
                defaults={
                    'content': post_data['content'],
                    'excerpt': post_data['excerpt'],
                    'author': admin_user,
                    'category': category,
                    'status': 'published',
                    'published_at': timezone.now(),
                    'featured': i < 3,  # Make first 3 posts featured
                }
            )
            
            if created:
                # Add tags to the post
                post_tags = [Tag.objects.get(name=tag) for tag in post_data['tags'] if Tag.objects.filter(name=tag).exists()]
                post.tags.set(post_tags)
                
                # Add some random additional tags
                additional_tags = random.sample(tags, min(3, len(tags)))
                for tag in additional_tags:
                    post.tags.add(tag)
                
                # Add random views
                post.views = random.randint(10, 500)
                post.save()
                
                self.stdout.write(f'Created post: {post.title}')
                
                # Create some sample comments
                for j in range(random.randint(1, 5)):
                    Comment.objects.create(
                        post=post,
                        name=f'User {j+1}',
                        email=f'user{j+1}@example.com',
                        content=f'This is a sample comment #{j+1} on the post "{post.title}". Great article!',
                        active=True
                    )

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created sample data:\n'
                f'- {len(categories)} categories\n'
                f'- {len(tags)} tags\n'
                f'- {posts_to_create} posts\n'
                f'- Sample comments\n'
                f'Admin user: admin/admin123'
            )
        )
