from django.contrib import admin
from django.utils.html import format_html


from .models import *


class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'description']
admin.site.register(UserProfile, UserProfileAdmin)

class ActivityAdmin(admin.ModelAdmin):
    search_fields = ['title', 'content']
    list_display = ['title', 'category', 'created_at']

    # def datee(self, obj):
    #
    #     zaman = obj.created_at.date()

        # return format_html(str(zaman).replace("-", "/"))


admin.site.register(Activities, ActivityAdmin)

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['title', 'cover']

admin.site.register(Category, CategoryAdmin)
admin.site.register(CoverGallery)
admin.site.register(VideoGallery)
admin.site.register(Contact)
admin.site.register(Aboutus)





