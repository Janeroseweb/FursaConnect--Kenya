from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),

    path(
        'opportunities/<int:opportunity_id>/', 
        views.opportunity_detail, 
        name='opportunity_detail'
    ),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(
        template_name='opportunities/login.html'
        ),
         name='login'
         ),
    path('logout/', auth_views.LogoutView.as_view(
        template_name='opportunities/logout.html'
    ), name='logout'),
    path('add-opportunity/', views.add_opportunity, name='add_opportunity'),
    path('profile/', views.my_profile, name='my_profile'),
]