from core.sitemaps import BilingualSitemap

from .models import Post


class BlogPostSitemap(BilingualSitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return Post.published.all()

    def has_german(self, item: Post) -> bool:
        return item.has_german

    def lastmod(self, obj: Post):
        return obj.updated_at

    def location(self, obj: Post) -> str:
        return obj.get_absolute_url()
