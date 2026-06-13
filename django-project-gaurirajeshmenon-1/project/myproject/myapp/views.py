from django.shortcuts import render

def home(request):
    return render(request, 'home.html', {'active': 'home'})

def about(request):
    return render(request, 'about.html', {'active': 'about'})

def contact(request):
    submitted = False
    if request.method == 'POST':
        submitted = True
    return render(request, 'contact.html', {'active': 'contact', 'submitted': submitted})
