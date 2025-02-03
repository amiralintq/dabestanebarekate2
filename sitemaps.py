from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from Main.models import Activities


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = "monthly"

    def items(self):
        return [ "category", "about", "contact"]

    def location(self, item):
        return reverse(item)

class ActivitiesSitemap(Sitemap):

    changefreq = "daily"
    priority = 0.9

    def items(self):
        return Activities.objects.all()

    def lastmod(self, obj):
        return obj.created_at

    def location(self, obj):
        return f"/activities/{obj.id}/"