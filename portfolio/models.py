from django.db import models

class SiteSetting(models.Model):
    site_name = models.CharField(max_length=200, default="Kaynaero Technocrats")
    logo = models.ImageField(upload_to='site/', blank=True, null=True)
    favicon = models.ImageField(upload_to='site/', blank=True, null=True)
    contact_email = models.EmailField(default="contact@kaynaero.com")
    phone_number = models.CharField(max_length=20, default="+254 700 000 000")
    address = models.TextField(default="Nairobi, Kenya")
    
    # Social Media Handles
    github_url = models.URLField(blank=True, verbose_name="GitHub URL")
    linkedin_url = models.URLField(blank=True, verbose_name="LinkedIn URL")
    twitter_url = models.URLField(blank=True, verbose_name="Twitter URL")
    facebook_url = models.URLField(blank=True, verbose_name="Facebook URL")
    instagram_url = models.URLField(blank=True, verbose_name="Instagram URL")
    youtube_url = models.URLField(blank=True, verbose_name="YouTube URL")
    
    class Meta:
        verbose_name_plural = "Site Settings"
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ensure only one instance exists
        if not self.pk and SiteSetting.objects.exists():
            # Load the existing instance
            existing = SiteSetting.objects.first()
            self.pk = existing.pk

    def save(self, *args, **kwargs):
        if not self.pk and SiteSetting.objects.exists():
            # Prevent creating new instance if one exists
            return SiteSetting.objects.first().save(*args, **kwargs)
        return super().save(*args, **kwargs)

    def __str__(self):
        return "Site Settings"

class Project(models.Model):
    PROJECT_TYPES = [
        ('aerospace', 'Aerospace Projects'),
        ('software', 'Software Projects'),
        ('creative', 'Creative/Visual Work'),
    ]
    
    title = models.CharField(max_length=200)
    project_type = models.CharField(max_length=20, choices=PROJECT_TYPES)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    technologies = models.CharField(max_length=300)
    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Skill(models.Model):
    SKILL_CATEGORIES = [
        ('aerospace', 'Aerospace Engineering'),
        ('programming', 'Programming'),
        ('tools', 'Tools & Software'),
    ]
    
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=SKILL_CATEGORIES)
    proficiency = models.IntegerField(help_text="Proficiency level from 1-100")
    icon_class = models.CharField(max_length=50, blank=True, help_text="Font Awesome icon class")

    def __str__(self):
        return self.name

class Experience(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    current = models.BooleanField(default=False)
    description = models.TextField()
    logo = models.ImageField(upload_to='experience/', blank=True, null=True)

    def __str__(self):
        return f"{self.title} at {self.company}"
