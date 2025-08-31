from django.shortcuts import render , redirect

from django.contrib.auth import logout

from danceAcademy.models import mstuser
from adminapp.models import addbatch,addcourse
from . import models
import datetime


# middleware start--------------------------------

def sessioncheckuser_middleware(get_response):
    def middleware(request):
        if request.path=='/studenthome/' or request.path=='/studenthome/courselist2/' or request.path=='/studenthome/batchlist2/' or request.path=='/studenthome/updateprofile/' or request.path=='/studenthome/logout1/' or request.path=='/studenthome/batchlist2/' or request.path=='/studenthome/updateprofile/' or request.path=='/studenthome/batchbooking/' or request.path=='/studenthome/successform/' or request.path=='/studenthome/mybatches/':
            if "emailid" not in request.session:
                response= redirect("/login/")
            else:
                response=get_response(request)
        else:
            response=get_response(request)
        return response
    return middleware
# middleware end--------------------------------


def studenthome(request):
    return render(request,"studenthome.html")

def logout1(request):
    logout(request)
    return redirect("http://localhost:8000/")

def updateprofile(request):
    if request.method=="GET":
        emailid=request.session.get("emailid")
        res=mstuser.objects.filter(emailid=emailid)
        return render (request,"updateprofile.html",{"res":res})
    else:
        sno=request.POST.get("sno")
        print(sno)
        name=request.POST.get("name")
        mob=request.POST.get("mob")
        pwd=request.POST.get("pwd")
        city=request.POST.get("city")
        print(city)
        mstuser.objects.filter(sno=sno).update(name=name,mob=mob,pwd=pwd,city=city)
        return redirect("/studenthome/")
    
def courselist2(request):
    res=addcourse.objects.all()
    return render (request,"courselist2.html",{'res':res})

def batchlist2(request):
    res=addbatch.objects.filter(batchstatus=1)
    return render (request,"batchlist2.html",{'res':res})


def batchbooking(request):
    if request.method=="GET":
        # for fatch id by url
        batchid=request.GET.get("batchid")
        print(batchid)
        res=addbatch.objects.filter(batchid=batchid)
        print(res)
        return render(request,"batchbooking.html",{'res':res})
    else:
        emailid=request.session.get("emailid")
        batchid=request.POST.get("batchid")
        batchtitle=request.POST.get("batchtitle")
        teachername=request.POST.get("teachername")
        batchtime=request.POST.get("batchtime")
        x=datetime.datetime.now()
        admissiondate=x.strftime("%Y-%m-%d")
        res=models.admission(batchid=batchid,admissiondate=admissiondate,batchtitle=batchtitle,batchtime=batchtime,emailid=emailid,teachername=teachername)
        # print(res)
        res.save()
        return redirect("/studenthome/successform/")

def successform(request):
    return render(request,"successform.html")

def mybatches(request):
    emailid=request.session.get("emailid")
    res=models.admission.objects.filter(emailid=emailid)
    # print(res)    
    # batchid=res[0].batchid
    # print(batchid)
    # res2=addbatch.objects.filter(batchid=batchid)
    # print(res2)
    return render(request,"mybatches.html",{'res':res})