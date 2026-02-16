from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.home,name='index'),
    path('about/',views.about,name='about'),
    path('contactus',views.contactus,name='contactus'),
]

