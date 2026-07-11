"""
URL configuration for Employeerecordmgmt project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path
from employee.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',index,name='index'),
    path('registation1/',registation1,name='registation1'),
    path('emp_login/',emp_login,name='emp_login'),
    path('emp_home/',emp_home,name='emp_home'),
    path('profile/',profile,name='profile'),
    path('logout/',Logout,name='logout'),
    path('myexperience/',myexperience,name='myexperience'),
    path('edit_myexperience/',edit_myexperience,name='edit_myexperience'),
    path('my_education/',my_education,name='my_education'),
    path('edit_myeducation/',edit_myeducation,name='edit_myeducation'),
    path('changepwd/',changepwd,name='changepwd'),

    path('admin_login/',admin_login,name='admin_login'),
    path('adminhome/',adminhome,name='adminhome'),
    path('changepwdadmin/',changepwdadmin,name='changepwdadmin'),
    path('allemp/',allemp,name='allemp'),
    path('edit_edu<int:pid>/',edit_edu,name='edit_edu'),
    path('delete_employee/<int:pid>',delete_employee,name='delete_employee'),
    path('editprofile<int:pid>/',editprofile,name='editprofile'),
    path('edit_exp<int:pid>/',edit_exp,name='edit_exp'),


]












