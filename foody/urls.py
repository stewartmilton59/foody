from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('webpages.urls'))
]

admin.site.index_titel = "Foddy website"
admin.site.site_header = "Foody website"
admin.site.site_title = "Foody website"
