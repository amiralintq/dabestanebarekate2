from django.template.context_processors import request
from django.views.generic import TemplateView
from django.shortcuts import render
from .models import *

def index(request):
    page = Pages.objects.all()
    context = {'page': page}
    return render(request, 'index.html', context)

def about(request):
    page = Pages.objects.all()
    context = {'page': page}
    return render(request, 'page-about.html', context)

def contact(request):
    page = Pages.objects.all()
    context = {'page': page}
    return render(request, 'page-contact.html', context)

def category(request):
    page = Pages.objects.all()
    context = {'page': page}
    return render(request, 'category.html', context)

def activityview(request, id):
    page = Activities.objects.get(id=id)
    context = {'page': page}
    return render(request, 'single-standard.html', context)







def index(request):

   activity_data = []
   all_activity = Activities.objects.all().order_by('-created_at')[:9]

   for activity in all_activity:
       activity_data.append({
           'id': activity.id,
           'title': activity.title,
           'cover': activity.cover.url,
           'category': activity.category.title,
           'created_at': activity.created_at.date(),
       })
   promote_data = []
   all_promote_activity = Activities.objects.filter(promote=True)
   for promote_activity in all_promote_activity:
       promote_data.append({
           'category': promote_activity.category.title,
           'title': promote_activity.title,
           'created_at': promote_activity.created_at.date(),
           'cover': promote_activity.cover.url if promote_activity.cover else None,

       })

   context = {
        'activity_data': activity_data,
        'promote_activity_data': promote_data,
    }
   return render(request, 'index.html', context)


def category(request):

   activity_data = []
   all_activity = Activities.objects.all().order_by('-created_at')[:9]

   for activity in all_activity:
       activity_data.append({
           'id': activity.id,
           'title': activity.title,
           'cover': activity.cover.url,
           'category': activity.category.title,
           'created_at': activity.created_at.date(),
       })


   context = {
        'activity_data': activity_data,
    }
   return render(request, 'category.html', context)



def activities(request):

   activity_data = []
   all_activity = Activities.objects.all().order_by('-created_at')[:9]

   for activity in all_activity:
       activity_data.append({
           'id': activity.id,
           'title': activity.title,
           'cover': activity.cover.url,
           'category': activity.category.title,
           'created_at': activity.created_at.date(),
       })


   context = {
        'activity_data': activity_data,
    }
   return render(request, 'single-standard.html', context)











