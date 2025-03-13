import jdatetime
from ckeditor.fields import RichTextField
from django.contrib.admin.actions import delete_selected
from django.contrib.auth.models import User
from django_jalali.db import models as jmodels
from django.db import models

def validate_file_extension(value):
    import os
    from django.core.exceptions import ValidationError
    ext = os.path.splitext(value.name)[1]
    valid_extension = ['.jpg', '.png', '.jpeg']
    if not ext.lower() in valid_extension:
        raise ValidationError('unsupported file extension')

def validate_video_extension(value):
    import os
    from django.core.exceptions import ValidationError
    ext = os.path.splitext(value.name)[1]
    valid_extension = ['.MOV','.avi','.mp4','.webm','.mkv']
    if not ext.lower() in valid_extension:
        raise ValidationError('unsupported file extension')

class Pages(models.Model):
    pass

class CoverGallery(models.Model):
    title = models.CharField(max_length=100, verbose_name="عنوان عکس", null=True, blank=True )
    image = models.FileField(upload_to='files/covergallery', validators=[validate_file_extension], blank=True, null=True, verbose_name="عکس را اضافه کنید")

    def __str__(self):
        return self.title

class VideoGallery(models.Model):
    title = models.CharField(max_length=100, verbose_name="عنوان ویدیو")
    video = models.FileField(upload_to='files/videogallery', validators=[validate_video_extension], null=True, blank=True, verbose_name='ویدیو را اضافه کنید')
    type = models.CharField(max_length=1000, null=True, blank=True)

    def __str__(self):
        return self.title


class Activities(models.Model):
    title = models.CharField(max_length=128, verbose_name="عنوان")
    cover = models.ManyToManyField(CoverGallery, null=True, blank=True, verbose_name="اضافه کردن عکس ها(اولین عکس اضافه شده به عنوان کاور به کار میرود)")
    video = models.ManyToManyField(VideoGallery, null=True, blank=True, verbose_name="اضافه کردن ویدیو ها")
    content = RichTextField(null=True, blank=True, verbose_name="توضیحات فعالیت")
    created_at = jmodels.jDateField(verbose_name="تاریخ انجام فعالیت")
    category = models.ForeignKey('Category', on_delete=models.CASCADE, null=False, blank=False)
    promote = models.BooleanField(default=False, verbose_name='ترفیع دادن')
    description_category = RichTextField(null=True, blank=True, verbose_name="توضیحات در قسمت (همه فهالیت ها)")

    class Meta:
        verbose_name_plural = 'فعالیت ها'

    def __str__(self):
        return self.title

class Aboutus(models.Model):
    title = models.CharField(max_length=128)
    cover = models.FileField(upload_to='files/aboutus', validators=[validate_file_extension])
    description = RichTextField(null=True, blank=True)
    short_description = models.TextField(max_length=512, null=True, blank=True)
    bale = models.CharField(max_length=512, null=True, blank=True)
    sruosh = models.CharField(max_length=512, null=True, blank=True)
    eitaa = models.CharField(max_length=512, null=True, blank=True)
    shaad = models.CharField(max_length=512, null=True, blank=True)

class Contact(models.Model):
    title = models.CharField(max_length=128)
    cover = models.FileField(upload_to='files/contact', validators=[validate_file_extension])
    description = RichTextField(null=True, blank=True)
    adress = RichTextField(null=True, blank=True)
    contact_informatoin = RichTextField(null=True, blank=True)




class Category(models.Model):
    title = models.CharField(max_length=128, null=False, blank=False)

    def __str__(self):
        return self.title
