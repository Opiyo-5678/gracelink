from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings


def volunteer(request):
    """Handle volunteer application form submissions"""
    if request.method == 'POST':
        # Get form data
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        location = request.POST.get('location', '').strip()
        area_of_interest = request.POST.get('area_of_interest', '').strip()
        availability = request.POST.get('availability', '').strip()
        skills = request.POST.get('skills', '').strip()
        motivation = request.POST.get('motivation', '').strip()
        previous_experience = request.POST.get('previous_experience', '').strip()
        how_did_you_hear = request.POST.get('how_did_you_hear', '').strip()
        
        # Validate required fields
        if not all([first_name, last_name, email, phone, location, area_of_interest, availability, skills, motivation]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'volunteers/volunteer.html')
        
        try:
            # Prepare email content
            full_name = f"{first_name} {last_name}"
            email_subject = f'[Volunteer Application] {full_name}'
            
            # Format area of interest
            area_display = {
                'education': 'Education & Mentorship',
                'elderly_care': 'Elderly Care & Support',
                'health': 'Health & Awareness Campaigns',
                'fundraising': 'Fundraising & Resource Mobilization',
                'admin': 'Administrative Support',
                'tech': 'Technical/IT Support',
                'other': 'Other'
            }.get(area_of_interest, area_of_interest)
            
            # Format availability
            availability_display = {
                'weekdays': 'Weekdays',
                'weekends': 'Weekends',
                'flexible': 'Flexible',
                'full_time': 'Full Time'
            }.get(availability, availability)
            
            email_body = f"""
New Volunteer Application Received

PERSONAL INFORMATION:
Name: {full_name}
Email: {email}
Phone: {phone}
Location: {location}

VOLUNTEER DETAILS:
Area of Interest: {area_display}
Availability: {availability_display}

SKILLS & EXPERTISE:
{skills}

MOTIVATION:
{motivation}

PREVIOUS EXPERIENCE:
{previous_experience if previous_experience else 'None provided'}

HOW DID THEY HEAR ABOUT US:
{how_did_you_hear if how_did_you_hear else 'Not specified'}

---
This application was submitted via the Grace Link Springs of Hope website volunteer form.
Please review and contact the applicant within 3-5 business days.
"""
            
            # Send email to Grace Link
            send_mail(
                subject=email_subject,
                message=email_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.VOLUNTEER_EMAIL],
                fail_silently=False,
            )
            
            # Send confirmation email to applicant
            confirmation_subject = 'Thank you for your Volunteer Application - Grace Link Springs of Hope'
            confirmation_body = f"""
Dear {first_name},

Thank you for applying to volunteer with Grace Link Springs of Hope!

We have received your application and are excited about your interest in joining our team. Here's what happens next:

1. Application Review: We will carefully review your application within 3-5 business days.
2. Interview/Orientation: If your application matches our current needs, we'll contact you for a brief interview or orientation session.
3. Get Started: Once approved, you'll begin your volunteering journey with us!

Your Application Summary:
• Area of Interest: {area_display}
• Availability: {availability_display}
• Location: {location}

If you have any questions in the meantime, please don't hesitate to contact us at graspecenter@gmail.com or call +254 725 758 842.

We look forward to working with you to make a positive impact in our community!

Best regards,
Grace Link Springs of Hope Team

---
Grace Link Springs of Hope Organization
Mabirikani, Bofa Road, Kilifi County, Kenya
Email: graspecenter@gmail.com
Phone: +254 725 758 842 | +254 739 789 026
Website: www.gracelinkspringsofhope.org

"Inclusion for Sustainable Change!"
"""
            
            send_mail(
                subject=confirmation_subject,
                message=confirmation_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=True,  # Don't fail if user email fails
            )
            
            messages.success(request, 'Thank you for applying! We have received your application and will contact you within 3-5 business days.')
            return redirect('volunteers:volunteer')
            
        except Exception as e:
            messages.error(request, 'Sorry, there was an error submitting your application. Please try again or contact us directly.')
            print(f"Email error: {e}")  # For debugging
            
    return render(request, 'volunteers/volunteer.html')