from django.contrib import admin
from django.urls import path
from Home import views

urlpatterns = [
    path("",views.login,name='login'),
    path("index",views.home, name='index'),
    path("register",views.register,name='register'),
    path("about",views.about,name='about'),
    path("contact",views.contact,name='contact'),
    path("types",views.types,name='types'),
    path("logout",views.logout,name="logout"),
]
