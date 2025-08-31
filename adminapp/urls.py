from django.contrib import admin

from django.urls import path

from . import views

urlpatterns = [
    path('',views.adminhome),
    path('addcourse/',views.addcourse),
    path('courselist/',views.courselist),
    path('addbatch/',views.addbatch),
    path('batchlist/',views.batchlist),
    path('logout1/',views.logout1),
    path('studentlist/',views.studentlist),
    path('editcourse1/',views.editcourse1),
    path('editcourse2/',views.editcourse2),
    path('editbatch1/',views.editbatch1),  #middleware 
    path('editbatch2/',views.editbatch2),
    path('addstudent/',views.addsudent),
    path('editstudent1/',views.editstudent1),
    path('editstudent2/',views.editstudent2),
    path('delstudent/',views.delstudent),
    path('delcourse/',views.delcourse),
    path('delbatch/',views.delbatch),
    path('upload1/',views.upload1),
]