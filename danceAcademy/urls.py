
from . import views

from django.contrib import admin
from django.urls import path ,include

# for display file
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home),
    path('register/',views.register),
    path('login/',views.login),
    path('adminhome/',include('adminapp.urls')),
    path('studenthome/',include("studentapp.urls")),
    path('img_dis/',views.img_dis),
    path('courselist1/',views.courselist1),
    path('batchlist1/',views.batchlist1),
    
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
