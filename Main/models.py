from django.contrib.auth.models import User
from django_jalali.db import models as jmodels
import datetime
import jdatetime
from jdatetime import datetime
from django.db import models


def validate_file_extension(value):
    import os
    from django.core.exceptions import ValidationError
    ext = os.path.splitext(value.name)[1]
    valid_extension = ['.jpg', '.png', '.jpeg']
    if not ext.lower() in valid_extension:
        raise ValidationError('unsupported file extension')

class Pages(models.Model):
    pass


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    description = models.TextField(max_length=512, null=True, blank=True)

    class Meta:
        verbose_name_plural = 'کاربر ها'

    def __str__(self):
        return self.user.first_name + ' ' + self.user.last_name

class Activities(models.Model):
    title = models.CharField(max_length=128)
    cover = models.FileField(upload_to="files/images/", null=False, blank=False,
                             validators=[validate_file_extension])
    description
    created_at = jmodels.jDateTimeField(auto_now_add=True)
    category = models.ForeignKey('Category', on_delete=models.CASCADE, null=True, blank=True)
    auther = models.ForeignKey(UserProfile, on_delete=models.CASCADE, null=False, blank=False)
    promote = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = 'فعالیت ها'

    def __str__(self):
        return self.title



class Category(models.Model):
    title = models.CharField(max_length=128, null=False, blank=False)
    cover = models.FileField(upload_to='files/Category_cover/', null=False, blank=False,
                             validators=[validate_file_extension])

    class Meta:
        verbose_name_plural = 'دسته بندی ها'

    def __str__(self):
        return self.title

