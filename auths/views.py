from django.shortcuts import render, redirect, get_object_or_404
from . models import Statistic, DataItem
from faker import Faker
from django.http import JsonResponse
from django.db.models import Sum
from django.utils.text import slugify


fake = Faker()

def main(request):
    qs = Statistic.objects.all()
    if request.method == 'POST':
        new_stat = request.POST.get('new-statistic')
        obj, _ = Statistic.objects.get_or_create(name=new_stat)
        if not obj.slug:
            obj.slug = slugify(obj.name)
            obj.save()  
        return redirect("auths:dashboard", obj.slug)
    return render(request, 'stats/main.html', { 'qs':qs})

def dashboard(request, slug):
    obj = get_object_or_404(Statistic, slug=slug)
    if request.user.is_authenticated and request.user.username:
        user_name = request.user.username
    else:
        from faker import Faker
        fake = Faker()
        user_name = fake.name()
    return render(request, 'stats/dashboard.html', {
        'name': obj.name,
        'slug': obj.slug,
        'data': obj.data,
        'user': user_name
    })
    

def chart_data(request, slug):
    obj = get_object_or_404(Statistic, slug=slug)
    
    qs = obj.data.values('owner').annotate(total=Sum('value'))
    
    chart_data = [x.get("total", 0) for x in qs]
    chart_labels = [x.get("owner", "Unknown") for x in qs]

    return JsonResponse({
        "chartData": chart_data,
        "chartLavels": chart_labels
    })