from core.sitemaps import BilingualSitemap

from .models import Service


class ServiceSitemap(BilingualSitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        return Service.objects.filter(is_published=True)

    def lastmod(self, obj: Service):
        return obj.updated_at

    def location(self, obj: Service) -> str:
        return obj.get_absolute_url()
