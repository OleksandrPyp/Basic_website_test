from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm


def home(request):
    return render(request, 'pages/home.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent!')
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'pages/contact.html', {'form': form})
