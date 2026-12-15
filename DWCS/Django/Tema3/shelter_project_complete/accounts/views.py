from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.utils import timezone
# Create your views here.
def signupuser(request):

  if request.method == 'GET': #currenttodosFirst time the page is loaded
    return render(request, 'accounts/signupuser.html', {'form':UserCreationForm()})
  
  else: 

    if request.POST['password1'] == request.POST['password2']:

      try:

        user = User.objects.create_user(request.POST['username'], password = request.POST['password1'])

        user.save() #Guarda al usuario en la base de datos
        login(request,user)
        return redirect('home')

      except IntegrityError:

        return render(request, 'accounts/signupuser.html', {'error': 'That username has already been taken'})
      
    else:

      return render(request, 'accounts/signupuser.html', {'error': 'Passwords did not match'})

def loginuser(request):
  if request.method == 'GET':
    return render(request, 'accounts/loginuser.html', {'form':AuthenticationForm()})
  else: #The user has already submitted the form
    user = authenticate(request, username = request.POST['username'], password = request.POST['password'])
    if user is None: #If the user doesn't exist or the password is not correct
      return render(request, 'accounts/loginuser.html',{'form':AuthenticationForm(), 'error': 'Username or password did not match'})
    else:
      login(request,user)
      return redirect('home')

@login_required
def logoutuser(request):
 if request.method == 'POST':
  logout(request)
 return redirect('home')