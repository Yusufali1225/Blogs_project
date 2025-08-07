"""
URL configuration for a project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from b.models import *
from b.views import *

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/v1/blogs_list', BlogsList.as_view()),
    path('api/v1/blogs_create',BlogsCreate.as_view()),
    # path('api/v1/blogs_update/<int:pk>/', BlogsUpdate.as_view()),
    # path('api/v1/blogs_destroy/<int:pk>/', BlogsDestroy.as_view()),

    path('api/v1/contact_list', ContactList.as_view()),
    path('api/v1/contact_create', ContactCreate.as_view()),
    # path('api/v1/contact_update<int:pk>', ContactUpdate.as_view()),
    # path('api/v1/contact_destroy<int:pk>', ContactDestroy.as_view()),

    path('api/auth/', include('djoser.urls')),
    path(r'auth/', include('djoser.urls.authtoken')),
]
