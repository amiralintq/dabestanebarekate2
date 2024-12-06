from django.shortcuts import render
from django.core.paginator import Paginator
from .models import *


def about(request):
    if Aboutus.objects.all().exists():
        About = Aboutus.objects.last()
    context = {'about': About}
    return render(request, 'page-about.html', context)


def contact(request):
    contact = ""
    if Contact.objects.all().exists():
        contact = Contact.objects.last()
    if Aboutus.objects.all().exists():
        aboutus = Aboutus.objects.last()
    context = {
        'about': aboutus,
        'contact': contact
    }
    return render(request, 'page-contact.html', context)

def category(request):
    category = Activities.objects.all().order_by('-created_at')
    paginator = Paginator(category, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    if Aboutus.objects.all().exists():
        aboutus = Aboutus.objects.last()
    context = {
        'page_obj': page_obj,
        'about': aboutus,
        'category': category,
               }
    return render(request, 'category.html', context)


def activityview(request, id):
    page = Activities.objects.get(id=id)
    if Aboutus.objects.all().exists():
        aboutus = Aboutus.objects.last()
    context = {
        'about': aboutus,
        'page': page,
               }
    return render(request, 'single-standard.html', context)


def handler404(request, exception):
    response = render(request, '404.html', {})
    response.status_code = 404
    return response

def handler500(request):
    response = render(request, '500.html', {})
    response.status_code = 500
    return response


def index(request):
   activity_data = []
   all_activity = Activities.objects.all().order_by('-created_at')[:10]
   About = ""
   if Aboutus.objects.all().exists():
       About = Aboutus.objects.last()

   for activity in all_activity:
       activity_data.append({
           'id': activity.id,
           'title': activity.title,
           'cover': activity.cover,
           'category': activity.category.title,
           'created_at': activity.created_at,
       })
   promote_data = []
   all_promote_activity = Activities.objects.filter(promote=True)
   for promote_activity in all_promote_activity:
       promote_data.append({
           'id': promote_activity.id,
           'category': promote_activity.category.title,
           'title': promote_activity.title,
           'created_at': promote_activity.created_at,
           'cover': promote_activity.cover,

       })

   context = {
        'about': About,
        'activity_data': activity_data,
        'promote_activity_data': promote_data,
    }
   return render(request, 'index.html', context)






