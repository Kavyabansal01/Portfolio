from django.contrib import messages
from django.shortcuts import render, redirect


def home(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        number = request.POST.get('number', '').strip()
        content = request.POST.get('content', '').strip()

        # For now the message is printed in the terminal running runserver.
        # Later you can save it to a model or send it by email.
        print('New contact message:', name, email, number, content)

        messages.success(request, 'Thanks! Your message has been sent.')
        return redirect('home')

    return render(request, 'home.html')