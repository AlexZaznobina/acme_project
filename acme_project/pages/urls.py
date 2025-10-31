from django.urls import path

from . import views

app_name = 'pages'

urlpatterns = [
    # path('', views.homepage, name='homepage'),
    path('', views.HomePageView.as_view(), name='homepage'),
]
