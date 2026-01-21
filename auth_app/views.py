from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

# Create your views here.


def new_user(request):
    form = UserCreationForm()
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('New User Created')

    template_path = 'auth_Tem/signup.html'
    context = {'form' : form}
    return render(request,template_path,context)


def log_in(request):

    template_path = 'auth_Tem/login.html'
    
    if request.method == 'POST':
        Username = request.POST.get('name')
        passw = request.POST.get('passw')

        user = authenticate(username = Username , password = passw)
        if user:
            login(request,user)
            return redirect('home_url')
        
    return render(request,template_path)


def log_out(request):
    logout(request)
    return redirect('home_url')

