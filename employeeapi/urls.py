"""
URL configuration for employeeapi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path,include
from employee import views
from rest_framework.authtoken import views as view1
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register('employee', views.EmployeeView)
router.register('users', views.UserView)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
path('login/', view1.obtain_auth_token),
    path('logout/', views.LogoutView.as_view())
]
