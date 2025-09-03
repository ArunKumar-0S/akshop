from django.shortcuts import render
from.forms import *
from.models import *
from django.contrib import messages


# Create your views here.
def homepage(request):
    return render(request,"homepage.html")
def aboutpage(request):
    return render(request,"aboutpage.html")
def login(request):
    return render(request,"login.html")
def registration(request):
    form=customer_form(request.POST)
    return render(request,"registration.html",{'form':form})
def reg1(request):
    f=customer_form(request.POST)
    if f.is_valid():
        f.save()
        messages.success(request,"Record Saved Successfully")
        messages.success(request,"!!!!")
        return registration(request)
    else:
        messages.success(request,"Record not Saved Successfully")
        return registration(request)
def gallery(request):
    return render(request,"gallery.html")
def contact(request):
    return render(request,"contact.html")
def addproduct(request):
    form=product_form(request.POST)
    return render(request,"admin/addproduct.html",{'form':form})
def product1(request):
    f=product_form(request.POST,request.FILES or None)
    if f.is_valid():
        f.save()
        messages.success(request,"Record Saved Hasebeen Successfully")
        messages.success(request,"!!!!")
        return addproduct(request)
    else:
        messages.success(request,"Record not Saved Hasebeen Successfully")
        return addproduct(request)
def adminhome(request):
    return render(request,"admin/adminhome.html")
def logout(request):
    return render(request,"admin/logout.html")
def viewcustomer(request):
    data=customer_register_model.objects.all()
    return render(request,"admin/viewcustomer.html",{"data":data})
def deletecustomer(request):
    cid=request.GET['id'] 
    data=customer_register_model.objects.all().filter(id=cid).delete() 
    return viewcustomer(request) 
def viewproduct(request):
    data=product_model.objects.all()
    return render(request,"admin/viewproduct.html",{"data":data})
def deleteproduct(request):
    pid=request.GET['id'] 
    data=product_model.objects.all().filter(id=pid).delete() 
    return viewproduct(request) 
def viewsales(request):
    data=cart_model.objects.all()
    return render(request,"admin/viewsales.html",{"data":data})
def custhome(request):
    id=request.session["id"]
    print(request.session["id"])
    return render(request,"Customer/custhome.html")
def custorders(request):
    id=request.session["id"]
    data=cart_model.objects.all().filter(cust_id=id)
    return render(request,"Customer/custorders.html",{"data":data})
def custcart(request):
    id=request.session["id"]
    return render(request,"Customer/custcart.html")
def custviewproduct(request):
    id=request.session["id"]
    data=product_model.objects.all()
    return render(request,"Customer/custviewproduct.html",{"data":data})
def Cust_Add_Cart(request):
    id=request.session["id"]
    prod_id=request.GET["pid"]
    print(prod_id)
    data=product_model.objects.all().filter(id=prod_id).values()
    print(data[0]["id"])
    print(data[0]["name"])
    print(data[0]["price"])
    C=cart_model()
    C.cust_id=id
    C.product_id=prod_id
    C.product_name=data[0]["name"]
    C.product_price=data[0]["price"]
    C.save()
    messages.success(request,"Order Confirmed.Check Your Cart")
    return custviewproduct(request) 
def login1(request):
    a=request.POST["t1"]
    b=request.POST["t2"]
    c=request.POST["t3"]
    if c=="admin":
        if(a=="admin" and b=="1234"):
            messages.success(request,"Login Successfully")
            return render(request,"admin/adminhome.html")
        else:
            messages.error(request,"Login Failed")
            return render(request,"login.html")
    elif c=="Customer":
        data=customer_register_model.objects.all().filter(id=a,password=b)
        if data:
            #Set session
            request.session["id"]=a
            print(request.session["id"])
            messages.success(request,"Login Successfully")
            return render(request,"Customer/custhome.html")
        else:
            messages.error(request,"Login Failed") 
            return render(request,"login.html")   
    return render(request,"login.html")   
