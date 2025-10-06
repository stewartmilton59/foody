from django import forms
from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.template import context


def homepage(request):
    return render(request, 'index.html')


def aboutpage(request):
    return render(request, 'about.html')


def blogpage(request):
    return render(request, 'blog.html')


def contactpage(request):
    return render(request, 'contact.html')


def featurepage(request):
    return render(request, 'feature.html')


def productpage(request):
    return render(request, 'product.html')


def moreProductsPage(request):
    return render(request, 'more.html')


def testimonialpage(request):
    return render(request, 'testimonial.html')


def signUp(request):
    form = UserCreationForm()
    context = {}
    return render(request, 'signUp.html')
