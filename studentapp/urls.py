from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path('',views.studenthome),#
    path('logout1/',views.logout1),#
    path('updateprofile/',views.updateprofile),#
    path('courselist2/',views.courselist2),#
    path('batchlist2/',views.batchlist2), #
    path('batchbooking/',views.batchbooking),#
    path('successform/',views.successform),#
    path('mybatches/',views.mybatches),
]
