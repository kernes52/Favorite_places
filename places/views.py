from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from .models import Place
from .forms import PlaceForm, RegisterForm
import random
from django.utils import timezone

def home(request):
    selected_place = None
    if request.method == 'POST' and 'random' in request.POST:
        places = Place.objects.filter(user=request.user) if request.user.is_authenticated else []
        if places.exists():
            weights = [place.rating for place in places]
            selected_place = random.choices(places, weights=weights, k=1)[0]
        else:
            messages.info(request, "Ви ще не додали жодного місця.")
    return render(request, 'places/home.html', {'selected_place': selected_place})

@login_required
def place_list(request):
    places = Place.objects.filter(user=request.user)
    return render(request, 'places/place_list.html', {'places': places})

@login_required
def place_detail(request, pk):
    place = get_object_or_404(Place, pk=pk, user=request.user)
    return render(request, 'places/place_detail.html', {'place': place})

@login_required
def place_add(request):
    if request.method == 'POST':
        form = PlaceForm(request.POST, request.FILES)
        if form.is_valid():
            place = form.save(commit=False)
            place.user = request.user
            place.save()
            messages.success(request, "Місце успішно додано!")
            return redirect('place_list')
        else:
            messages.error(request, "Помилка у формі. Перевірте дані.")
    else:
        form = PlaceForm()
    return render(request, 'places/place_add.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})