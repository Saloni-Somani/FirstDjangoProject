from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth.models import User
from django.contrib import auth

def register(request):
    
    if request.method == "POST":
        # Create User
        # Check if password Match
        if request.POST["password"] == request.POST["confirmpassword"]:
            try:
                user=User.objects.get(username=request.POST['username'])
                return render(request,'register.html',{'error':'Username is already Taken, Try Something else..'})
            except User.DoesNotExist:
                user=User.objects.create_user(username=request.POST['username'],password=request.POST['password'])
                return render(request, "login.html")
        else:
            return render(request,'register.html',{'error':'Passwords not Match'})
            
    else:
        return render(request, "register.html")
    # return HttpResponse("This is my Home Page")

def home(request):
    return render(request, "index.html")

def login(request): 
    if request.method == "POST":
        uname=request.POST['username']
        pwd=request.POST['password']
        user= auth.authenticate(username=uname,password=pwd)
        if user is not None:
            auth.login(request,user)
            return redirect('index')
        else:
            return render(request,'login.html',{'error':'Username or Password is incorrect'})
    else:
        return render(request,'login.html')
    # return HttpResponse("This is my Home Page")

def about(request):
    return HttpResponse("This is my About us Page")

def types(request):
    return HttpResponse("This is our collections...")

def contact(request):
    return HttpResponse("This is my Contact us Page")

def logout(request):
    if request.method =="POST":
        auth.logout(request)
        return redirect('login')
    return redirect('index')

