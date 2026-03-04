from django.shortcuts import render

# Create your views here.
def index(request):
    template = 'index.html'
    return render(request,template)


def about(request):
    template = 'about.html'
    return render(request, template)


def news(request):
    template = 'news.html'
    return render(request, template)


def contacts(request):
    template = 'contacts.html'
    return render(request, template)


def catalog(request):
    items = ['Товар 1', 'Товар 2', 'Товар 3']
    template = 'catalog.html'
    return render(request, template, {'items': items})