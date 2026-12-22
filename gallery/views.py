from django.shortcuts import render
from .models import Painting

def home(request):
    paintings = Painting.objects.filter(image__isnull=False)  # Filter paintings that have an image
    return render(request, 'gallery/home.html', {'paintings': paintings})