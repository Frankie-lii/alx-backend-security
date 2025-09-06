#!/usr/bin/env python3
from django.shortcuts import render
from django.http import HttpResponse
from ratelimit.decorators import ratelimit
from django.contrib.auth import authenticate, login

# Rate limit settings:
# Authenticated users: 10 requests/min
# Anonymous users: 5 requests/min

@ratelimit(key='ip', rate='10/m', method='POST', block=True)
@ratelimit(key='ip', rate='5/m', method='POST', block=True)
def login_view(request):
        """
            A simple login view with IP-based rate limiting.
                """
                    if request.method == 'POST':
                                username = request.POST.get('username')
                                        password = request.POST.get('password')
                                                user = authenticate(request, username=username, password=password)
                                                        if user is not None:
                                                                        login(request, user)
                                                                                    return HttpResponse("Logged in successfully")
                                                                                        return HttpResponse("Invalid credentials", status=401)
                                                                                        return render(request, 'ip_tracking/login.html')

