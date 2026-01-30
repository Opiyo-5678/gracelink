from django.shortcuts import render, redirect
from django.contrib import messages
from .models import HeroSlide, ImpactStatistic, Testimonial
from blog.models import BlogPost
from gallery.models import GalleryImage
from django.core.mail import send_mail, EmailMessage
from django.conf import settings
from django.template.loader import render_to_string

def home(request):
    """Homepage view"""
    hero_slides = HeroSlide.objects.filter(is_active=True)[:3]
    impact_stats = ImpactStatistic.objects.filter(is_active=True)[:4]
    featured_testimonials = Testimonial.objects.filter(is_featured=True, is_active=True)[:3]
    recent_posts = BlogPost.objects.filter(is_published=True)[:3]
    gallery_images = GalleryImage.objects.filter(is_featured=True)[:6]
    
    context = {
        'hero_slides': hero_slides,
        'impact_stats': impact_stats,
        'testimonials': featured_testimonials,
        'recent_posts': recent_posts,
        'gallery_images': gallery_images,
    }
    return render(request, 'core/home.html', context)


def about(request):
    """About us page"""
    from .models import TeamMember
    team_members = TeamMember.objects.filter(is_active=True)
    context = {'team_members': team_members}
    return render(request, 'core/about.html', context)


def contact(request):
    """Handle contact form submissions"""
    if request.method == 'POST':
        # Get form data
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()
        
        # Validate required fields
        if not all([name, email, subject, message]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'core/contact.html')
        
        try:
            # Prepare email content
            email_subject = f'[Contact Form] {subject}'
            email_body = f"""
New Contact Form Submission

From: {name}
Email: {email}
Phone: {phone if phone else 'Not provided'}

Subject: {subject}

Message:
{message}

---
This message was sent via the Grace Link Springs of Hope website contact form.
"""
            
            # Send email to Grace Link
            send_mail(
                subject=email_subject,
                message=email_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
                fail_silently=False,
            )
            
            # Send confirmation email to user
            confirmation_subject = 'Thank you for contacting Grace Link Springs of Hope'
            confirmation_body = f"""
Dear {name},

Thank you for reaching out to Grace Link Springs of Hope. We have received your message and will get back to you as soon as possible.

Your message:
Subject: {subject}
{message}

Best regards,
Grace Link Springs of Hope Team

---
Grace Link Springs of Hope Organization
Mabirikani, Bofa Road, Kilifi County, Kenya
Email: graspecenter@gmail.com
Phone: +254 725 758 842 | +254 739 789 026
"""
            
            send_mail(
                subject=confirmation_subject,
                message=confirmation_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=True,  # Don't fail if user email fails
            )
            
            messages.success(request, 'Thank you for your message! We will get back to you soon.')
            return redirect('contact')
            
        except Exception as e:
            messages.error(request, 'Sorry, there was an error sending your message. Please try again or contact us directly.')
            print(f"Email error: {e}")  # For debugging
            
    return render(request, 'core/contact.html')


def get_involved(request):
    """Get involved page - donate, volunteer, partner"""
    return render(request, 'core/get_involved.html')
