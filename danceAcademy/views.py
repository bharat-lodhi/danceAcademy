from django.shortcuts import render , redirect

from . import models

from adminapp.models import fileupload,addbatch,addcourse

from danceAcademy import settings

# from django.http import HttpResponse


def home(request):
    return render(request,"home.html")

def register(request):
    if request.method=="POST":
        name=request.POST.get("name1")
        mob=request.POST.get("mob")
        emailid=request.POST.get("emailid")
        pwd=request.POST.get("pwd")
        dob=request.POST.get("dob")
        gender=request.POST.get("gender")
        city=request.POST.get("city")
        role="student"
        try :
            if models.mstuser.objects.filter(emailid=emailid):
                return render (request,"register.html",{"output":"Email is alredy Exist"})
            else:
                obj=models.mstuser(name=name,mob=mob,emailid=emailid,pwd=pwd,dob=dob,gender=gender,city=city,role=role)    
                obj.save()
                return render(request,"login.html")
        except Exception as a:
            print(a)
            return render (request,"register.html",{"output":"Duplicate Not Allow !"})
    else:
        return render (request,"register.html")


def login(request):
    if request.method=="POST":
        emailid=request.POST.get("emailid")
        pwd=request.POST.get("pwd")
        
        res1=models.mstuser.objects.filter(emailid=emailid)
        res2=models.mstuser.objects.filter(pwd=pwd)
        check=request.POST.get("check")
        
        if (len(res1)>0 and len(res2)>0):
            if res1[0].pwd==res2[0].pwd:
                role=res1[0].role
            else:
                return render(request,"login.html",{"output":"Invalid Password !!"})
            print("Login Success !!")
            name=res1[0].name
            
            # for make session--------------
            request.session["role"]=role
            request.session["emailid"]=emailid
            request.session["name"]=name
            #---------------------------------
            
                
            #-------for set Cookie--------
            if check:
                if (role=="admin"):
                    response = redirect('/adminhome/')
                else:
                    response = redirect('/studenthome/')
                response.set_cookie('emailid',emailid,max_age=3600*24)
                response.set_cookie('pwd',pwd,max_age=3600*24)
                return response
            #----------------------------- 
            
            if role=="student":
                print("welcome student")
                return redirect("/studenthome/")
            else:
                print("welcome admin")
                return redirect("/adminhome/")
        else:
            if len(res1)>0:
                return render(request,"login.html",{"output":"Invalid Password !"}) 
            elif len(res2)>0:
                return render(request,"login.html",{"output":"Invalid Email-Id !"}) 
            else:
                return render(request,"login.html",{"output":"Invalid Email-Id  and Password!"}) 
    else:
       
        # for get cookies-----
        if request.COOKIES.get("emailid") is not None:
            emailid=request.COOKIES['emailid']
            pwd=request.COOKIES['pwd']
            return render(request,"login.html",{'emailid':emailid,'pwd':pwd})
        #---------------------
        return render(request,"login.html")



url= settings.MEDIA_URL
# media_url=settings.MEDIA_URL

def img_dis(request):
    files=fileupload.objects.all()
    return render(request,"event.html",{"files":files,'url':url})


def courselist1(request):
    res=addcourse.objects.all()
    return render (request,"courselist1.html",{"res":res})

def batchlist1(request):
    res=addbatch.objects.all()
    # print(res)
    return render (request,"batchlist1.html",{'res':res})