from django.shortcuts import render
from .models import Project, Skill, Experience, SiteSetting

def get_site_settings():
    """Helper function to get or create site settings"""
    settings, created = SiteSetting.objects.get_or_create(
        pk=1,
        defaults={
            'site_name': 'Kaynaero Technocrats',
            'contact_email': 'contact@kaynaero.com',
            'phone_number': '+254 700 000 000',
            'address': 'Nairobi, Kenya'
        }
    )
    return settings

def home(request):
    featured_projects = Project.objects.filter(featured=True)
    skills = Skill.objects.all()
    experiences = Experience.objects.all().order_by('-start_date')
    site_settings = get_site_settings()
    
    context = {
        'featured_projects': featured_projects,
        'skills': skills,
        'experiences': experiences,
        'site_settings': site_settings,
    }
    return render(request, 'portfolio/index.html', context)

def projects(request):
    aerospace_projects = Project.objects.filter(project_type='aerospace')
    software_projects = Project.objects.filter(project_type='software')
    creative_projects = Project.objects.filter(project_type='creative')
    site_settings = get_site_settings()
    
    context = {
        'aerospace_projects': aerospace_projects,
        'software_projects': software_projects,
        'creative_projects': creative_projects,
        'site_settings': site_settings,
    }
    return render(request, 'portfolio/projects.html', context)

def skills(request):
    aerospace_skills = Skill.objects.filter(category='aerospace')
    programming_skills = Skill.objects.filter(category='programming')
    tools_skills = Skill.objects.filter(category='tools')
    site_settings = get_site_settings()
    
    context = {
        'aerospace_skills': aerospace_skills,
        'programming_skills': programming_skills,
        'tools_skills': tools_skills,
        'site_settings': site_settings,
    }
    return render(request, 'portfolio/skills.html', context)

def about(request):
    experiences = Experience.objects.all().order_by('-start_date')
    site_settings = get_site_settings()
    context = {
        'experiences': experiences,
        'site_settings': site_settings,
    }
    return render(request, 'portfolio/about.html', context)

def contact(request):
    site_settings = get_site_settings()
    context = {
        'site_settings': site_settings,
    }
    return render(request, 'portfolio/contact.html', context)
