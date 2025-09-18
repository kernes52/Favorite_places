from django.urls import path
from django.contrib.auth import views as auth_views
from .views import home, place_list, place_detail, place_add, register

urlpatterns = [
    path('', home, name='home'),
    path('places/', place_list, name='place_list'),
    path('places/<int:pk>/', place_detail, name='place_detail'),
    path('places/add/', place_add, name='place_add'),
    path('accounts/register/', register, name='register'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]