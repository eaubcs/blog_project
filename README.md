# Django Blog Application

A complete, production-ready blog web application built with Django and styled with Tailwind CSS.

## Features

### Core Functionality
- **Blog Posts**: Create, edit, and publish blog posts with rich content
- **Categories & Tags**: Organize posts with categories and tags
- **Comments System**: Allow readers to comment on posts (with moderation)
- **Search**: Full-text search across posts
- **Pagination**: Efficient pagination for better performance
- **Newsletter**: Email subscription system
- **Admin Interface**: Comprehensive Django admin for content management

### User Experience
- **Responsive Design**: Mobile-first design with Tailwind CSS
- **Modern UI**: Clean, professional interface
- **SEO Optimized**: Meta tags, structured URLs, and semantic HTML
- **Fast Loading**: Optimized queries and efficient templates
- **Accessibility**: WCAG compliant design elements

### Technical Features
- **Image Handling**: Featured images for posts with proper optimization
- **View Tracking**: Post view counters
- **Reading Time**: Automatic reading time calculation
- **Related Posts**: Smart content recommendations
- **Social Sharing**: Built-in social media sharing buttons
- **Newsletter Integration**: AJAX-powered subscription system

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory**
   ```bash
   cd bolg
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser account**
   ```bash
   python manage.py createsuperuser
   ```

6. **Create necessary directories**
   ```bash
   mkdir media
   mkdir media/blog
   mkdir media/blog/images
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Blog: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Usage

### Admin Interface
1. Log in to the admin interface at `/admin/`
2. Create categories and tags for organizing content
3. Create and publish blog posts
4. Manage comments and newsletter subscriptions
5. Monitor site statistics

### Content Management
- **Posts**: Create rich content with categories, tags, and featured images
- **Categories**: Organize posts into logical groups
- **Tags**: Add relevant tags for better discoverability
- **Comments**: Moderate reader comments
- **Newsletter**: Manage email subscriptions

### Customization
- **Templates**: Located in `templates/` directory
- **Static Files**: CSS and other assets in `static/` directory
- **Settings**: Configure blog behavior in `bolg/settings.py`

## Project Structure

```
bolg/
├── bolg/                   # Main project directory
│   ├── settings.py         # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── core/                   # Blog app
│   ├── models.py          # Database models
│   ├── views.py           # View functions
│   ├── urls.py            # App URL patterns
│   ├── admin.py           # Admin configuration
│   ├── forms.py           # Form definitions
│   └── migrations/        # Database migrations
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   └── core/              # App-specific templates
├── static/                # Static files (CSS, JS, images)
├── media/                 # User-uploaded files
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Models

### Post
- Title, slug, content, excerpt
- Author, category, tags
- Featured image, status, publication date
- View count, reading time calculation

### Category
- Name, slug, description
- Automatic slug generation

### Tag
- Name, slug
- Automatic slug generation

### Comment
- Post association, author information
- Content, moderation status
- Nested replies support

### Newsletter
- Email subscription management
- Active/inactive status

## Configuration

### Settings
Key settings in `bolg/settings.py`:
- `BLOG_POSTS_PER_PAGE`: Number of posts per page (default: 5)
- `BLOG_ALLOW_COMMENTS`: Enable/disable comments (default: True)
- `MEDIA_URL` and `MEDIA_ROOT`: Media file handling
- `STATIC_URL` and `STATIC_ROOT`: Static file handling

### Database
- Default: SQLite (for development)
- Production: Configure PostgreSQL or MySQL in settings

## Deployment

### Production Checklist
1. Set `DEBUG = False` in settings
2. Configure `ALLOWED_HOSTS`
3. Set up proper database (PostgreSQL recommended)
4. Configure static file serving
5. Set up media file handling
6. Configure email backend for newsletters
7. Set up HTTPS
8. Configure caching (Redis recommended)

### Environment Variables
Create a `.env` file for production:
```
SECRET_KEY=your-secret-key
DEBUG=False
DATABASE_URL=your-database-url
ALLOWED_HOSTS=your-domain.com
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Security

- CSRF protection enabled
- SQL injection protection via Django ORM
- XSS protection in templates
- Secure password handling
- Admin interface protection

## Performance

- Database query optimization
- Efficient pagination
- Static file compression
- Image optimization support
- Caching-ready architecture

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers

## License

This project is open source and available under the MIT License.

## Support

For issues and questions:
1. Check the Django documentation
2. Review the code comments
3. Create an issue in the repository
4. Contact the development team

## Changelog

### Version 1.0.0
- Initial release
- Complete blog functionality
- Admin interface
- Responsive design
- Comment system
- Newsletter integration
