from django.shortcuts import render,redirect

from . import models

from django.contrib.auth import logout
from danceAcademy.models import mstuser


#---------------for filr upload---------------------------
from django.core.files.storage import FileSystemStorage
#------------------------------------------


# middleware start----------------------------------------

def sessioncheckadmin_middleware(get_response):
    def middleware(request):
        if request.path=='/adminhome/' or request.path=='/adminhome/addcourse/' or request.path=='/adminhome/addbatch/' or request.path=='/adminhome/courselist/' or request.path=='/adminhome/batchlist/' or request.path=='/adminhome/logout1/' or request.path=='/adminhome/studentlist/' or request.path=='/adminhome/editcourse1/' or request.path=='/adminhome/editcourse2/':
            if "emailid" not in request.session:
                response= redirect("/login/")
            else:
                response=get_response(request)
        else:
            response=get_response(request)
        return response
    return middleware
# middleware end-----------------------------------------


def adminhome(request):
    
    # for get the session values
    role=request.session.get("role")
    name=request.session.get("name")
    emailid=request.session.get("emailid")
    print(role)
    print(emailid)
    #--------------------------------------
    return render(request,"adminhome.html",{"role":role,"name":name})

def addcourse(request):
    if request.method == 'POST':
        category=request.POST.get("category")
        coursename=request.POST.get("coursename")
        fees=request.POST.get("fees")
        duration=request.POST.get("duration")
        coursedetails=request.POST.get("coursedetails")
        res=models.addcourse(category=category,coursename=coursename,fees=fees,duration=duration,coursedetails=coursedetails)
        res.save()
        return render (request,"addcourse.html",{'msg':'Course added Successfully !'})
    else:
        return render (request,"addcourse.html")
    
def courselist(request):
    res=models.addcourse.objects.all()
    return render (request,"courselist.html",{"res":res})


def addbatch(request):
    if request.method=="GET":
        #for get records from the addcourse table
        res=models.addcourse.objects.all()
        #------------------------------------------------
        return render(request,"addbatch.html",{'res':res,'msg':''})
    else:
        courseid=request.POST.get("courseid")
        batchtitle=request.POST.get("batchtitle")
        startdate=request.POST.get("startdate")
        batchtime=request.POST.get("batchtime")
        teachername=request.POST.get("teachername")
        obj=models.addbatch(courseid_id=courseid,batchtitle=batchtitle,startdate=startdate,batchtime=batchtime,teachername=teachername)
        obj.save()
        return render(request,"addbatch.html",{'res':'','msg':'Record Saved !'})

def batchlist(request):
    res=models.addbatch.objects.all()
    return render (request,"batchlist.html",{'res':res})

def studentlist(request):
    res=mstuser.objects.filter(role="student")
    return render (request,"studentlist.html",{'res':res})


def logout1(request):
    logout(request)
    return redirect("http://localhost:8000")

def editcourse1(request):
    res=models.addcourse.objects.all()
    return render(request,"editcourse1.html",{"res":res})

def editcourse2(request):
    if request.method=="GET":
        courseid=request.GET.get("courseid")
        print(courseid)
        res=models.addcourse.objects.filter(courseid=courseid)
        return render (request,"editcourse2.html",{'res':res})
    else:
        #FOR EDIT RECORDS
        category=request.POST.get("category")
        coursename=request.POST.get("coursename")
        duration=request.POST.get("duration")
        fees=request.POST.get("fees")
        courseid=request.POST.get("courseid")
        coursedetails=request.POST.get("coursedetails")
        print(category,coursename,duration,fees,coursedetails)
        # models.addcourse.objects.filter(courseid=courseid).update(category=category,coursename=coursename,duration=duration,fees=fees,coursedetails=coursedetails)
        record=models.addcourse.objects.filter(courseid=courseid).update(category=category,coursename=coursename,duration=duration,fees=fees,coursedetails=coursedetails)
        print(record)
        return redirect("/adminhome/courselist/")
    
def editbatch1(request):
    res=models.addbatch.objects.all()
    return render (request,"editbatch1.html",{'res':res})

def editbatch2(request):
    if request.method=="GET":
        batchid=request.GET.get("batchid")
        print(batchid)
        res1=models.addcourse.objects.all()
        res=models.addbatch.objects.filter(batchid=batchid)
        return render(request,"editbatch2.html",{'res':res,'res1':res1})
    else:
        # for edit records
        courseid=request.POST.get("courseid")
        batchtitle=request.POST.get("batchtitle")
        startdate=request.POST.get("startdate")
        teachername=request.POST.get("teachername")
        batchid=request.POST.get("batchid")
        batchtime=request.POST.get("batchtime")
        models.addbatch.objects.filter(batchid=batchid).update(courseid_id=courseid,batchtitle=batchtitle,startdate=startdate,teachername=teachername,batchtime=batchtime)
        return redirect("/adminhome/editbatch1/")
    
def addsudent(request):
    if request.method=="POST":
        name=request.POST.get("name")
        mob=request.POST.get("mob")
        emailid=request.POST.get("emailid")
        pwd=request.POST.get("pwd")
        dob=request.POST.get("dob")
        gender=request.POST.get("gender")
        city=request.POST.get("city")
        role="student"
        try :
            if mstuser.objects.filter(emailid=emailid):
                return render (request,"addstudent.html",{"output":"Email is alredy Exist"})
            else:
                obj=mstuser(name=name,mob=mob,emailid=emailid,pwd=pwd,dob=dob,gender=gender,city=city,role=role)    
                obj.save()
                return render(request,"addstudent.html",{'output2':'Registration successful !'})
        except Exception as a:
            print("ERROR",a)
            return render (request,"addstudent.html",{"output":a})
    else:
        return render (request,"addstudent.html")


def editstudent1(request):
    res=mstuser.objects.filter(role="student")
    return render (request,"editstudent1.html",{'res':res})

def editstudent2(request):
    if request.method=="GET":
        sno=request.GET.get("sno")
        res=mstuser.objects.filter(sno=sno)
        return render (request,"editstudent2.html",{"res":res})
    else:
        sno=request.POST.get("sno")
        print(sno)
        name=request.POST.get("name")
        mob=request.POST.get("mob")
        dob=request.POST.get("dob")
        pwd=request.POST.get("pwd")
        city=request.POST.get("city")
        print(city)
        mstuser.objects.filter(sno=sno).update(name=name,mob=mob,pwd=pwd,dob=dob,city=city)
        return redirect("/adminhome/")
    
def delstudent(request):
    sno=request.GET.get("sno")
    print(sno)
    obj=mstuser.objects.get(sno=sno)
    obj.delete()
    return redirect("/adminhome/editstudent1/")

def delcourse(request):
    courseid=request.GET.get("courseid")
    print("Course ID",courseid)
    obj=models.addcourse.objects.get(courseid=courseid)
    obj.delete()
    return redirect("/adminhome/editcourse1/")

def delbatch(request):
    batchid=request.GET.get("batchid")
    print("batch ID",batchid)
    obj=models.addbatch.objects.get(batchid=batchid)
    obj.delete()
    return redirect("/adminhome/editbatch1/")

def upload1(request):
    if request.method=="GET":
        return render(request,"upload1.html")
    else:
        name=request.POST.get("name")
        file=request.FILES["file"]
        print(name,file)
        fs = FileSystemStorage()
        
        file=fs.save(file.name,file)
        print(file)
        obj=models.fileupload(name=name,file=file)
        obj.save()
        return redirect ("/adminhome/")

    