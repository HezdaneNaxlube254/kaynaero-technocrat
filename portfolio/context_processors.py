from .models import SiteSetting

def site_settings(request):
    """Make site settings available globally in templates"""
    try:
        settings = SiteSetting.objects.first()
        if not settings:
            settings = SiteSetting.objects.create(
                site_name="Kaynaero Technocrats",
                contact_email="contact@kaynaero.com",
                phone_number="+254 700 000 000",
                address="Nairobi, Kenya"
            )
    except:
        settings = None
    
    return {
        'site_settings': settings
    }
