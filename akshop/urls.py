"""
URL configuration for akshop project.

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
from django.urls import path
from myapp.views import *
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path("home",homepage,name="home"),
    path("about",aboutpage,name="about"),
    path("login",login,name="login"),
    path("login1",login1,name="login1"),
    path("gallery",gallery,name="gallery"),
    path("registrationt",registration,name="registration"),
    path("contact",contact,name="contact"),
    path("adminhome",adminhome,name="adminhome"),
    path("addproduct",addproduct,name="addproduct"),
    path("logout",logout,name="logout"),
    path("viewcustomer",viewcustomer,name="viewcustomer"),
    path("viewproduct",viewproduct,name="viewproduct"),
    path("viewsales",viewsales,name="viewsales"),
    path("custhome",custhome,name="custhome"),
    path("custorders",custorders,name="custorders"),
    path("custcart",custcart,name="custcart"),
    path("custviewproduct",custviewproduct,name="custviewproduct"),
    path("reg1",reg1,name="reg1"),
    path("product1",product1,name="product1"),
    path("deleteproduct",deleteproduct,name="deleteproduct"),
    path("deletecustomer",deletecustomer,name="deletecustomer"),
    path("Cust_Add_Cart",Cust_Add_Cart,name="Cust_Add_Cart"),
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)


