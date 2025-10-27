from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout 
from django.shortcuts import redirect, render

# Create your views here.
def index(request):
    return render(request, 'index.html')

def user_login(request):
    return render(request, 'login.html')

def user_logout(request):
        return render(request, 'logout.html')

def user_signup(request):
    if request.method == 'POST':
        # Perform logout logic here
        username = request.POST.get('username')
        password = request.POST.get('password')
        repatpassword = request.POST.get('repatpassword')
        email = request.POST.get('email')
        if  password == repatpassword:
           try:
               user =  User.objects.create_user(username, password, email)
               user.save()
               login(request, user)
               return redirect('/')
           except Exception as e:
                error_message="error creating user: " + str(e)
                return render(request, 'signup.html', {'error_message': error_message})
        
        else:
            error_message="Passwords do not match."
            return render(request, 'signup.html', {'error_message': error_message})


    else:
        return render(request, 'signup.html')


