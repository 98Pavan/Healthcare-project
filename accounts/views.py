from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from .models import Profile


def signup_view(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        gender = request.POST.get('gender')
        purpose = request.POST.get('purpose')

        username = email  # Using email as username

        # Check if user exists
        if User.objects.filter(username=username).exists():
            return render(
                request,
                'registration/signup.html',
                {'error': 'Email already registered'}
            )

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=fullname
        )

        # Create profile
        Profile.objects.create(
            user=user,
            phone=phone,
            gender=gender,
            purpose=purpose
        )

        # Auto login
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)

        return redirect('book_appointment')  # After signup → appointment page

    return render(request, 'registration/signup.html')



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('email')  # Using email as username
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('book_appointment')  # After login → appointment page

        # Wrong email or password
        return render(
            request,
            'registration/login.html',
            {'error': 'Invalid email or password'}
        )

    return render(request, 'registration/login.html')
