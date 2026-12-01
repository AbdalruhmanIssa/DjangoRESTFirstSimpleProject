from django.urls import path
from . import views
urlpatterns = [
    # Add your URL patterns here if you have any views to map to URLs
    path('index/', views.index, name='index'),]
#path('', views.index, name='index'), create a new path for the index view