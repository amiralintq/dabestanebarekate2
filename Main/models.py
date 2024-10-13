import jdatetime
from ckeditor.fields import RichTextField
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
    title = models.CharField(max_length=100)
    image = models.FileField(upload_to='files/covergallery', validators=[validate_file_extension])

    def __str__(self):
        return self.title

class VideoGallery(models.Model):
    title = models.CharField(max_length=100)
    video = models.FileField(upload_to='files/videogallery', validators=[validate_video_extension], null=True, blank=True)

    def __str__(self):
        return self.title


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    description = models.TextField(max_length=512, null=True, blank=True)

    class Meta:
        verbose_name_plural = 'کاربر ها'

    def __str__(self):
        return self.user.first_name + ' ' + self.user.last_name

class Activities(models.Model):
    title = models.CharField(max_length=128)
    cover = models.ManyToManyField(CoverGallery)
    video = models.ManyToManyField(VideoGallery)
    content = RichTextField(null=True, blank=True)
    created_at = jmodels.jDateField()
    category = models.ForeignKey('Category', on_delete=models.CASCADE, null=True, blank=True)
    auther = models.ForeignKey(UserProfile, on_delete=models.CASCADE, null=False, blank=False)
    promote = models.BooleanField(default=False)
    description_category = RichTextField(null=True, blank=True, verbose_name="توضیحات در دسته بندی")

    class Meta:
        verbose_name_plural = 'فعالیت ها'

    def __str__(self):
        return self.title

class Aboutus(models.Model):
    title = models.CharField(max_length=128)
    cover = models.FileField(upload_to='files/aboutus', validators=[validate_file_extension])
    description = RichTextField(null=True, blank=True)
    short_description = models.TextField(max_length=512, null=True, blank=True)
    image_gallery = models.ManyToManyField(CoverGallery)
    bale = models.CharField(max_length=512, null=True, blank=True)
    sruosh = models.CharField(max_length=512, null=True, blank=True)
    eitaa = models.CharField(max_length=512, null=True, blank=True)
    shaad = models.CharField(max_length=512, null=True, blank=True)
    description_category = models.CharField(max_length=1000 ,null=True, blank=True)

class Contact(models.Model):
    title = models.CharField(max_length=128)
    cover = models.FileField(upload_to='files/contact', validators=[validate_file_extension])
    description = RichTextField(null=True, blank=True)
    adress = RichTextField(null=True, blank=True)
    contact_informatoin = RichTextField(null=True, blank=True)





class Category(models.Model):
    title = models.CharField(max_length=128, null=False, blank=False)
    cover = models.FileField(upload_to='files/Category_cover/', null=False, blank=False,
                             validators=[validate_file_extension])

    class Meta:
        verbose_name_plural = 'دسته بندی ها'

    def __str__(self):
        return self.title

