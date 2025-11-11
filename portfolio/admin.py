from django.contrib import admin
from .models import Project, Skill, Experience, SiteSetting

@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'contact_email']
    fieldsets = (
        ('Basic Information', {
            'fields': ('site_name', 'logo', 'favicon')
        }),
        ('Contact Information', {
            'fields': ('contact_email', 'phone_number', 'address')
        }),
        ('Social Media', {
            'fields': (
                'github_url',
                'linkedin_url', 
                'twitter_url',
                'facebook_url',
                'instagram_url',
                'youtube_url'
            ),
            'classes': ('collapse',)  # Makes this section collapsible
        }),
    )
    
    def has_add_permission(self, request):
        # Only allow one instance
        return not SiteSetting.objects.exists()

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'project_type', 'featured', 'created_at']
    list_filter = ['project_type', 'featured']
    search_fields = ['title', 'description']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency']
    list_filter = ['category']
    search_fields = ['name']

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'start_date', 'end_date', 'current']
    list_filter = ['current']
    search_fields = ['title', 'company']
