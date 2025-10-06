from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage),
    path('about/', views.aboutpage),
    path('blog/', views.blogpage),
    path('contact/', views.contactpage),
    path('feature/', views.featurepage),
    path('product/', views.productpage),
    path('more', views.moreProductsPage),
    path('testimonial/', views.testimonialpage),
    path('signUp', views.signUp),
]
