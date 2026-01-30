# Grace Link Springs of Hope Website

A professional Django-based website for Grace Link Springs of Hope Organization - a community-based organization in Kilifi, Kenya working on education, elderly care, and community empowerment.

## Features

- **Responsive Design**: Mobile-first, professional design based on logo colors
- **Content Management**: Full Django admin panel for easy content updates
- **Programs Management**: GRASP Academy, Elderly Care, Youth Empowerment, etc.
- **Blog/News System**: Post updates and news articles
- **Photo & Video Gallery**: Showcase your work with images and YouTube videos
- **Impact Stories**: Share success stories and testimonials
- **Volunteer Registration**: Online volunteer application form
- **Contact Forms**: Easy communication with visitors
- **No Clutter Design**: Clean, professional layouts without unnecessary icons

## Technology Stack

- **Backend**: Django 5.0.1
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Fonts**: Google Fonts (Lora + Open Sans)

## Color Scheme (from Logo)

- Primary Green: `#2E5F4E`
- Teal Blue: `#4A8FA5`
- Golden Orange: `#E8A44F`
- Sun Yellow: `#F4B85E`

## Installation Instructions

### Prerequisites

- Python 3.10 or higher
- MySQL Server
- pip (Python package manager)

### Step 1: Clone/Download the Project

Download the project files to your computer.

### Step 2: Create Virtual Environment

```bash
# Navigate to project directory
cd gracelink_website

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Setup MySQL Database

1. Open MySQL and create a database:

```sql
CREATE DATABASE gracelink_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. Update `gracelink/settings.py` with your MySQL credentials:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'gracelink_db',
        'USER': 'your_mysql_username',    # Change this
        'PASSWORD': 'your_mysql_password', # Change this
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### Step 5: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### Step 7: Collect Static Files

```bash
python manage.py collectstatic
```

### Step 8: Run Development Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` to see your website!

## Admin Panel

Access the admin panel at `http://127.0.0.1:8000/admin` using your superuser credentials.

### What You Can Manage in Admin:

1. **Hero Slides** - Homepage banner images and text
2. **Impact Statistics** - Numbers showing your impact
3. **Programs** - Add/edit your organization's programs
4. **Blog Posts** - Publish news and updates
5. **Gallery Images & Videos** - Photo and video gallery
6. **Impact Stories** - Success stories and testimonials
7. **Team Members** - Executive committee and staff
8. **Testimonials** - Community testimonials
9. **Volunteer Applications** - View volunteer registrations
10. **Contact Messages** - View contact form submissions

## Project Structure

```
gracelink_website/
├── gracelink/              # Main project settings
│   ├── settings.py         # Configuration file
│   ├── urls.py             # Main URL routing
│   └── wsgi.py             # WSGI config
├── core/                   # Core app (home, about, contact)
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── admin.py            # Admin configuration
│   └── urls.py             # URL routing
├── programs/               # Programs app
├── blog/                   # Blog/news app
├── gallery/                # Gallery and stories app
├── volunteers/             # Volunteer registration app
├── static/                 # Static files (CSS, JS, images)
│   ├── css/
│   │   └── style.css       # Main stylesheet
│   ├── js/
│   └── images/
│       └── logo.jpg        # Your logo
├── templates/              # HTML templates
│   ├── base.html           # Base template
│   └── core/
│       ├── home.html       # Homepage
│       ├── about.html      # About page
│       └── contact.html    # Contact page
├── media/                  # User uploaded files
├── manage.py               # Django management script
└── requirements.txt        # Python dependencies
```

## Adding Content

### Adding Hero Slides (Homepage Banner)

1. Go to Admin → Hero Slides → Add Hero Slide
2. Upload image, add title and subtitle
3. Set order (lower numbers appear first)
4. Mark as active

### Adding Programs

1. Go to Admin → Programs → Add Program
2. Fill in program details, description, objectives
3. Upload a program image
4. Add program activities (inline)
5. Mark as featured to show on homepage

### Adding Blog Posts

1. Go to Admin → Blog Posts → Add Blog Post
2. Write title, content, and excerpt
3. Upload featured image
4. Mark as published
5. Optionally mark as featured for homepage

### Adding Gallery Images

1. Go to Admin → Gallery Images → Add Gallery Image
2. Upload image and add description
3. Assign to category
4. Mark as featured to show on homepage

### Adding Impact Stories

1. Go to Admin → Impact Stories → Add Impact Story
2. Write the story with details
3. Upload featured image
4. Mark as published and optionally featured

## Customization

### Changing Colors

Edit `static/css/style.css` and modify the CSS variables at the top:

```css
:root {
    --color-primary: #2E5F4E;
    --color-secondary: #4A8FA5;
    --color-accent: #E8A44F;
    /* ... etc */
}
```

### Adding Your Photos

Place your photos in appropriate directories:
- Hero images: `media/hero/`
- Program images: `media/programs/`
- Blog images: `media/blog/`
- Gallery images: `media/gallery/photos/`
- Team photos: `media/team/`

Or upload directly through the admin panel.

### Updating Contact Information

Edit the footer section in `templates/base.html` to update:
- Address
- Email
- Phone numbers
- Social media links

## Deployment

### For Production:

1. Update `settings.py`:
   - Set `DEBUG = False`
   - Add your domain to `ALLOWED_HOSTS`
   - Change `SECRET_KEY` to a secure random string

2. Use a production-ready web server (Gunicorn, uWSGI)
3. Set up Nginx or Apache as reverse proxy
4. Use a production database server
5. Enable HTTPS with SSL certificate
6. Set up automatic backups

## Support

For questions or issues:
- Email: graspecenter@gmail.com
- Phone: +254 725 758 842 / +254 739 789 026

## License

Copyright © 2025 Grace Link Springs of Hope Organization. All rights reserved.

## Credits

Built with Django and love for the community.
