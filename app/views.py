from django.shortcuts import render
from app.forms import *
from app.models import *
from django.http import HttpResponse, HttpResponseRedirect
from django.core.mail import send_mail
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.contrib.auth.models import User


def registration(request):

    EUMFO = UserMF()
    EPMFO = ProfileMF()

    d = {'EUMFO': EUMFO, 'EPMFO': EPMFO}

    if request.method == 'POST':

        NMUMFDO = UserMF(request.POST)
        NMPMFDO = ProfileMF(request.POST, request.FILES)

        if NMUMFDO.is_valid() and NMPMFDO.is_valid():

            MUMFDO = NMUMFDO.save(commit=False)

            pw = NMUMFDO.cleaned_data['password']

            MUMFDO.set_password(pw)

            MUMFDO.save()

            MPMFDO = NMPMFDO.save(commit=False)

            MPMFDO.username = MUMFDO

            MPMFDO.save()

            send_mail(
                'Registration',
                'Registration is successful',
                'biswajit7328@gmail.com',
                [MUMFDO.email],
                fail_silently=False
            )

            return HttpResponse('Registration Successful')

        else:
            return HttpResponse('Invalid Data')

    return render(request, 'registration.html', d)


def home(request):

    d = {}

    if request.session.get('username'):

        username = request.session.get('username')

        d = {'username': username}

    return render(request, 'home.html', d)


def user_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        AUO = authenticate(username=username, password=password)

        if AUO:

            if AUO.is_active:

                login(request, AUO)

                request.session['username'] = username

                return HttpResponseRedirect(reverse('home'))

            else:
                return HttpResponse('Inactive User')

        else:
            return HttpResponse('Invalid Credentials')

    return render(request, 'user_login.html')


@login_required
def user_logout(request):

    logout(request)

    return HttpResponseRedirect(reverse('home'))


@login_required
def profile_display(request):

    username = request.session['username']

    UO = User.objects.get(username=username)

    PO = Profile.objects.get(username=UO)

    d = {'UO': UO, 'PO': PO}

    return render(request, 'profile_display.html', d)


@login_required
def change_password(request):

    if request.method == "POST":

        new_password = request.POST['new_password']

        username = request.session['username']

        UO = User.objects.get(username=username)

        UO.set_password(new_password)

        UO.save()

        return HttpResponseRedirect(reverse('user_login'))

    return render(request, 'change_password.html')