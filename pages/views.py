from django.shortcuts import render

# Create your views here.
def home_pages(request):
    return render(request, 'index.html')

def about_pages(request):
    return render(request, 'about.html')

def contacts_pages(request):
    context = {
        "phone" : "+998881234567",
        "email" : "example@gmail.com",
        "telegram" : "@username",
        "github" : "https://github.com/Amirshox-TUIT",
        "linkedin" : "https://www.linkedin.com/in/amirshox-tuit",
    }
    return render(request, 'contacts.html', context)