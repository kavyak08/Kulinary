from django.shortcuts import render,redirect
from user_app.models import UserDb
from django.contrib import messages


# Create your views here.

def signup(request):
    return render(request,"signup.html")

def login(request):
    return render(request,"login.html")


def save_user(request):
    if request.method == "POST":
        fnam = request.POST.get('fname')
        unam = request.POST.get('usrn')
        mob = request.POST.get('mob')
        em = request.POST.get('email')
        ps = request.POST.get('pswd')
        rps = request.POST.get('rpswd')

    obj = UserDb(Name=fnam,Username=unam,Mobile=mob,Email=em,Password=ps,Rpassword=rps)



    if UserDb.objects.filter(Username=unam).exists():
        messages.warning(request, "User Already Exists..")
        return redirect(signup)
    elif UserDb.objects.filter(Email=em).exists():
        messages.warning(request,"Email address Already exists...!")
        return redirect(signup)

    obj.save()

    return redirect(login)
    obj.save()

    return redirect(log_in)