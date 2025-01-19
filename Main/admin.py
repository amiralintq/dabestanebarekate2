from django.contrib import admin
import os
from .models import *


class ActivityAdmin(admin.ModelAdmin):
    search_fields = ['title', 'content']
    fieldsets = [
        ('اضافه کردن فعالیت جدید' ,{
            'fields': ('title' , 'content', 'created_at', 'cover', 'video','promote','description_category'),
        }),
    ]

    def save_model(self, request, obj, form, change):
        obj.category = Category.objects.get(id=1)
        obj.save()


class VideoAdmin(admin.ModelAdmin):
    fieldsets = (
        ('اطلاعات فیلم', {
            'fields': ("title", "video"),
            'description': 'فیلم و نام فیلم را وارد کنید'
        }),
    )

    def save_model(self, request, obj, form, change):
        file_extension = os.path.splitext(obj.video.url)
        obj.type = str(file_extension[1][-3:])
        obj.save()

    def get_model_perms(self, *args, **kwargs):
        perms = admin.ModelAdmin.get_model_perms(self, *args, **kwargs)
        perms['list_hide'] = True
        return perms
    # def datee(self, obj):
    #
    #     zaman = obj.created_at.date()

        # return format_html(str(zaman).replace("-", "/"))


admin.site.register(Activities, ActivityAdmin)

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['title']

admin.site.register(Category, CategoryAdmin)
admin.site.register(CoverGallery)
admin.site.register(VideoGallery, VideoAdmin)
admin.site.register(Contact)
admin.site.register(Aboutus)





