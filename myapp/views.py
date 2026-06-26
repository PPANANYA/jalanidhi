import smtplib
from datetime import datetime
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User, Group

# Create your views here.
from myapp.models import *


def login_get(request):
    return render(request, 'login.html')


def login_post(request):
    username = request.POST['username']
    password = request.POST['password']
    if not username or not password:
        messages.warning(request, 'user and password required')
        return redirect('/myapp/login_get/')
    check = authenticate(request, username=username, password=password)
    if check is not None:
        login(request, check)
        if check.groups.filter(name='Admin').exists():
            return redirect('/myapp/admin_home_get/')

        elif check.groups.filter(name='SubAdmin').exists():
                return redirect('/myapp/subadmin_home_get/')

        else:
            return redirect('/myapp/login_get/')

    else:
        return redirect('/myapp/login_get/')


# ------------ADMIN

@login_required(login_url='/myapp/login_get/')
def changepassword_get(request):
    return render(request, 'admin/changepassword.html')


def changepassword_post(request):
    Currentpassword = request.POST['Currentpassword']
    newpassword = request.POST['newpassword']
    confirmpassword = request.POST['confirmpassword']

    a = request.user
    if a.check_password(Currentpassword):
        if newpassword == confirmpassword:
            a.set_password(newpassword)
            a.save()
            logout(request)
            return redirect('/myapp/login_get/')
        else:
            messages.warning(request, 'new password and confirm password must be same')
            return redirect('/myapp/changepassword_get/')
    else:
        messages.warning(request, 'Invalid password')
        return redirect('/myapp/changepassword_get/#a')

@login_required(login_url='/myapp/login_get/')
def sendreply_get(request, id):
    a = Complaint.objects.get(id=id)
    return render(request, 'admin/sendreply.html', {'data': a})


def sendreplay_post(request):
    id = request.POST['id']
    replay = request.POST['replay']

    a = Complaint.objects.get(id=id)
    a.Reply = replay
    a.Status = 'replied'
    a.save()
    messages.success(request,'replay sented successfully')
    return redirect('/myapp/viewcomplaint_get/#a')

@login_required(login_url='/myapp/login_get/')
def viewcomplaint_get(request):
    a = Complaint.objects.all().order_by("-id")
    return render(request, 'admin/viewcomplaint.html', {'data': a})

@login_required(login_url='/myapp/login_get/')
def viewConsumer_get(request):
    a = Consumer.objects.all().order_by("-id")
    return render(request, 'admin/view consumer.html', {'data': a})

@login_required(login_url='/myapp/login_get/')
def viewFeedback_get(request):
    a = Feedback.objects.all().order_by("-id")
    return render(request, 'admin/viewfeedback.html', {'data': a})

@login_required(login_url='/myapp/login_get/')
def viewconnectionRequests_get(request):
    a = ConnectionRequest.objects.all().order_by("-id")
    return render(request, 'admin/view area.html', {'data': a})


@login_required(login_url='/myapp/login_get/')
def admin_home_get(request):
    return render(request, 'admin/index.html')

# MANAGE SUBADMIN


def Add_Subadmin_get(request):
    b=Area.objects.all()
    return render(request, 'admin/add subadmin.html',{'data':b})

def Add_Subadmin_post(request):
    Name = request.POST['Name']
    Email = request.POST['email']
    phone = request.POST['phone']

    photo = request.FILES['photo']
    fs=FileSystemStorage()
    from datetime import datetime
    date=datetime.now().strftime("%Y%m%d%H%M%S")+".jpg"
    fs.save(date,photo)
    path=fs.url(date)

    pin = request.POST['pin']
    place = request.POST['place']
    post = request.POST['post']
    district = request.POST['district']
    area = request.POST['area']

    if User.objects.filter(username=Email).exists():
        messages.warning(request, 'email already in use')
        return redirect('/myapp/Add_Subadmin_get/')

    user=User.objects.create_user(username=Email,password=phone)
    user.groups.add(Group.objects.get(name="SubAdmin"))
    user.save()

    a = SubAdmin()
    a.Name = Name
    a.Email= Email
    a.Phone= phone
    a.Photo= path
    a.Pin=pin
    a.Place = place
    a.Post = post
    a.District = district
    a.status = "Pending"
    a.AUTHUSER = user
    a.AREA_id= area
    a.save()
    messages.success(request,'Added complete')
    return redirect('/myapp/viewSubadmin_get/#a')





def edit_Subadmin_get(request,id):
    a=SubAdmin.objects.get(id=id)
    b=Area.objects.all()
    return render(request, 'admin/edit subadmin.html',{'data':a,'data1':b})

def edit_Subadmin_post(request):
    Name = request.POST['Name']
    email = request.POST['Email']
    phone = request.POST['Phone']
    pin = request.POST['Pin']
    place = request.POST['Place']
    post = request.POST['Post']
    district = request.POST['District']
    area = request.POST['area']
    id = request.POST['id']
    a = SubAdmin.objects.get(id=id)


    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        fs = FileSystemStorage()
        from datetime import datetime
        date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
        fs.save(date, photo)
        path = fs.url(date)
        a.Photo = path
        a.save()


    a.Name = Name
    a.Email= email
    a.Phone= phone
    a.Pin=pin
    a.Place = place
    a.Post = post
    a.District = district
    a.status = "Pending"
    a.AREA_ID= area
    a.save()
    messages.success(request,'Edited complete')
    return redirect('/myapp/viewSubadmin_get/#a')
@login_required(login_url='/myapp/login_get/')
def view_consumer_details(request, id):
    consumer = Consumer.objects.get(id=id)
    return render(request, 'subadmin/consumer details.html', {'consumer': consumer})

@login_required(login_url='/myapp/login_get/')
def viewSubadmin_get(request):
    a = SubAdmin.objects.all().order_by("-id")
    return render(request, 'admin/view subadmin.html', {'data': a})



@login_required(login_url='/myapp/login_get/')
def delete_subadmin(request,id):
    SubAdmin.objects.get(AUTHUSER_id=id).delete()
    User.objects.get(id=id).delete()
    messages.warning(request,'Subadmin account has been deleted successfully')
    return redirect('/myapp/viewSubadmin_get/#a')




# MANAGE AREA


@login_required(login_url='/myapp/login_get/')
def view_Area_get(request):
    a = Area.objects.all().order_by("-id")
    return render(request, 'admin/view area.html', {'data': a})


@login_required(login_url='/myapp/login_get/')
def add_Area_get(request):
    return render(request,'admin/add area.html')

@login_required(login_url='/myapp/login_get/')
def add_Area_post(request):
    AreaName=request.POST['AreaName']

    if Area.objects.filter(AreaName=AreaName).exists():
        messages.warning(request, 'AreaName already in use')
        return redirect('/myapp/add_Area_get/#a')

    data = Area()
    data.AreaName = AreaName
    data.save()
    messages.success(request,'Added successfully')
    return redirect('/myapp/view_Area_get/#a')



@login_required(login_url='/myapp/login_get/')
def edit_Area_get(request,id):
    a=Area.objects.get(id=id)
    return render(request,'admin/edit area.html',{"data":a})

@login_required(login_url='/myapp/login_get/')
def edit_Area_post(request):
    AreaName=request.POST['AreaName']
    id=request.POST['id']

    data = Area.objects.get(id=id)
    data.AreaName = AreaName
    data.save()
    messages.success(request,'Added successfully')
    return redirect('/myapp/view_Area_get/#a')

@login_required(login_url='/myapp/login_get/')
def delete_area(request,id):
    Area.objects.get(id=id).delete()
    messages.success(request,'Deleted successfully')
    return redirect('/myapp/view_Area_get/#a')


def logout_get(request):
    logout(request)
    return redirect('/myapp/login_get/')


# SUBADMIN

@login_required(login_url='/myapp/login_get/')
def subadmin_home_get(request):
    return render(request,'subadmin/index.html')


@login_required(login_url='/myapp/login_get/')
def subchangepassword_get(request):
    return render(request, 'subadmin/changepassword.html')


def subchangepassword_post(request):
    Currentpassword = request.POST['Currentpassword']
    newpassword = request.POST['newpassword']
    confirmpassword = request.POST['confirmpassword']

    a = request.user
    if a.check_password(Currentpassword):
        if newpassword == confirmpassword:
            a.set_password(newpassword)
            a.save()
            logout(request)
            return redirect('/myapp/login_get/')
        else:
            messages.warning(request, 'new password and confirm password must be same')
            return redirect('/myapp/subchangepassword_get/')
    else:
        messages.warning(request, 'Invalid password')
        return redirect('/myapp/subchangepassword_get/')
@login_required(login_url='/myapp/login_get/')
def viewprofile(request):
    data=SubAdmin.objects.get(AUTHUSER_id=request.user)
    return render(request,'subadmin/view profile.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def view_ConnectionReq(request):
    data = ConnectionRequest.objects.filter(AREA__subadmin__AUTHUSER=request.user ,Status="pending").order_by("-id")
    return render(request,'subadmin/view requesst.html',{'data':data})

def approve_ConnectionReq(request, id):
    ConnectionRequest.objects.filter(id=id).update(Status='Approved')
    messages.success(request, "request approved successfully")
    return redirect('/myapp/view_approve_ConnectionReq/')


def rejected_ConnectionReq(request, id):
    ConnectionRequest.objects.filter(id=id).update(Status='Rejected')
    messages.success(request, "request rejected successfully")
    return redirect('/myapp/view_rejected_ConnectionReq/')


@login_required(login_url='/myapp/login_get/')
def view_approve_ConnectionReq(request):
    data=ConnectionRequest.objects.filter(Status="approved").order_by("-id")
    return render(request,'subadmin/view approved .html',{'data':data})


@login_required(login_url='/myapp/login_get/')
def view_rejected_ConnectionReq(request):
    data=ConnectionRequest.objects.filter(Status="rejected").order_by("-id")
    return render(request,'subadmin/view reject.html',{'data':data})


from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required(login_url='/myapp/login_get/')
def view_payment_status(request):

    subadmin = SubAdmin.objects.get(AUTHUSER=request.user)

    data = Payment.objects.filter(
        BILL__CONNECTIONREQUEST__AREA=subadmin.AREA
    ).order_by("-id")

    return render(request, 'subadmin/view payment.html', {'data': data})

#
#
# @login_required(login_url='/myapp/login_get/')
# def view_payment_status(request):
#     data=Payment.objects.all()
#     return render(request,'subadmin/view payment.html',{'data':data})


@login_required(login_url='/myapp/login_get/')
def view_notification(request):
    data=Notification.objects.all()
    return render(request,'subadmin/view notification.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def sendNotifications_get(request):
    return render(request, 'subadmin/send notification.html')


def sendNotifications_post(request):
    notification = request.POST['Notifications']

    a=Notification()
    a.message=notification
    a.Date=datetime.now().today()
    a.SUBADMIN=SubAdmin.objects.get(AUTHUSER_id=request.user)
    a.save()
    return redirect('/myapp/view_rejected_ConnectionReq/#a')



@login_required(login_url='/myapp/login_get/')
def Addbill_get(request,id):
    a=ConnectionRequest.objects.get(id=id)
    return render(request,'subadmin/add bill.html',{"data":a})


@login_required(login_url='/myapp/login_get/')
def add_Bill_post(request):
    id = request.POST['id']
    amount = request.POST['amount']
    CurrentReading = request.POST['CurrentReading']
    due_date = request.POST['due_date']

    data = Billing()
    data.Amount = amount
    data.CONNECTIONREQUEST=ConnectionRequest.objects.get(id=id)
    data.BillDate = datetime.now().today()
    data.DueDate = due_date
    data.CurrentReading = CurrentReading
    data.Status = 'pending'
    data.save()
    messages.success(request, 'Bill added successfully')
    return redirect('/myapp/view_approve_ConnectionReq/#a')




@login_required(login_url='/myapp/login_get/')
def view_Bill(request,id):
    a=Billing.objects.filter(CONNECTIONREQUEST_id=id)
    return render(request,'subadmin/view bill.html',{'data':a})



@login_required(login_url='/myapp/login_get/')
def delete_bill(request,id):
    Billing.objects.get(id=id).delete()
    messages.success(request,'Deleted successfully')
    return redirect('/myapp/view_approve_ConnectionReq/#a')

@login_required(login_url='/myapp/login_get/')
def delete_noti(request,id):
    Notification.objects.get(id=id).delete()
    messages.success(request,'Deleted successfully')
    return redirect('/myapp/view_notification/#a')


def forgetpassword_get(req):
    return render(req,'forgetpassword.html')


def forgetpassword_post(req):
    if req.method == 'POST':
        email = req.POST.get('forget','').strip()
        try:
            user=User.objects.get(email=email)
        except User.DoesNotExist:
            messages.warning(req,'Email does not exist')
            return redirect('/myapp/login_get/')
        import random
        psw = random.randint(1000,9999)

        user.set_password(str(psw))
        user.save()

        try:
            server=smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login('trainingstarted@gmail.com', 'nlxasujxgazlbmgz')

            subject = "Password Reset - Construction App"
            body = "Your new password is: "+str(psw)
            msg = f"Subject: {subject}\n\n{body}"

            server.sendmail("trainingstarted@gmail.com",email, msg)
            server.quit()

            messages.success(req,'Password reset Successfuly. Please check your mail for new password')
            return  redirect('/myapp/login_get/')
        except Exception as e:
            messages.warning(req,'Faild to reset password')
            return  redirect('/myapp/login_get_web/')


    messages.warning(req,'Faild to reset password')
    return redirect('/myapp/login_get')





# CONSUMER


def user_signup_post(request):
    name = request.POST['name']
    photo = request.FILES['photo']
    email = request.POST['email']
    phone = request.POST['phoneno']
    gender = request.POST['gender']
    place = request.POST['place']
    post = request.POST['post']
    district = request.POST['district']
    pin = request.POST['pin']
    house = request.POST['housename']
    password = request.POST['password']
    confirm_password = request.POST['confirm_password']

    # Password check
    if password != confirm_password:
        return JsonResponse({'status': 'password do not match'})

    # Email check
    if User.objects.filter(username=email).exists():
        return JsonResponse({'status': 'email exists'})

    # Phone check
    if Consumer.objects.filter(Phone=phone).exists():
        return JsonResponse({'status': 'phone exists'})

    # Create user
    user = User.objects.create_user(username=email, password=password)
    user.groups.add(Group.objects.get(name='Consumer'))
    user.save()

    # Handle photo
    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d-%H%M%S') + '.jpg'
    fs.save(date, photo)
    path = fs.url(date)

    # Save Consumer
    obj = Consumer()
    obj.Name = name
    obj.Email = email
    obj.Gender = gender
    obj.Phone = phone
    obj.HouseName = house
    obj.Place = place
    obj.Post = post
    obj.District = district
    obj.Pin = pin
    obj.Photo = path
    obj.AUTHUSER = user
    obj.save()

    return JsonResponse({'status': 'ok'})


def user_login_post(request):
    username=request.POST['Username']
    password=request.POST['Password']

    check=authenticate(request,username=username,password=password)
    if check is  not None:

        if check.groups.filter(name='Consumer').exists():
             return JsonResponse({'status':'ok','lid':(check.id)})
        else:
            return JsonResponse({'status':'no'})
    else:
        return JsonResponse({'status':'no'})


def user_view_profile(request):
    lid = request.POST['lid']

    try:
        data = Consumer.objects.get(AUTHUSER=lid)

        return JsonResponse({
            'status': 'ok',
            'name': data.Name,
            'photo': data.Photo,
            'email': data.Email,
            'phone': data.Phone,
            'gender': data.Gender,
            'house_name': data.HouseName,
            'place': data.Place,
            'post': data.Post,
            'district': data.District,
            'pin': data.Pin,
            'status_field': data.Status,
        })

    except Consumer.DoesNotExist:
        return JsonResponse({'status': 'not found'})

def user_editprofile_post(request):
    name = request.POST['name']
    email = request.POST['email']
    phone = request.POST['phoneno']
    gender = request.POST['gender']
    place = request.POST['place']
    post = request.POST['post']
    district = request.POST['district']
    pin = request.POST['pin']
    house = request.POST['housename']
    lid = request.POST['lid']

    obj = Consumer.objects.get(AUTHUSER_id=lid)

    # ✅ Email check (exclude current user)
    if User.objects.filter(username=email).exclude(id=obj.AUTHUSER.id).exists():
        return JsonResponse({'status': 'email exists'})

    # ✅ Phone check (exclude current user)
    if Consumer.objects.filter(Phone=phone).exclude(id=obj.id).exists():
        return JsonResponse({'status': 'phone exists'})

    # ✅ Update User table also
    user = obj.AUTHUSER
    user.username = email
    user.save()

    # ✅ Image upload
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d-%H%M%S') + '.jpg'
        filename = fs.save(date, photo)
        path = fs.url(filename)
        obj.Photo = path

    # ✅ Update fields
    obj.Name = name
    obj.Email = email
    obj.Gender = gender
    obj.Phone = phone
    obj.HouseName = house
    obj.Place = place
    obj.Post = post
    obj.District = district
    obj.Pin = pin

    obj.save()

    return JsonResponse({'status': 'ok'})


def userchangepassword(request):
    id = request.POST['lid']
    currentpassword = request.POST['currentpassword']
    newpassword = request.POST['newpassword']
    confirmpassword = request.POST['confirmpassword']

    a=User.objects.get(id=id)
    if a.check_password(currentpassword):
        if newpassword==confirmpassword:
            a.set_password(newpassword)
            a.save()
            logout(request)
            return JsonResponse({'status':'ok'})
        else:
            return JsonResponse({'status':'no'})
    else:
        return JsonResponse({'status': 'no'})


def sendcomplaint(request):
    complaint=request.POST['complaint']
    id=request.POST['lid']
    obj=Complaint()
    obj.Reply='pending'
    obj.Complaint=complaint
    obj.Status='pending'
    obj.Date=datetime.now().today()
    obj.CONSUMER=Consumer.objects.get(AUTHUSER_id=id)
    obj.save()
    return JsonResponse({'status':'ok'})



def viewreply(request):
    id=request.POST['lid']
    print(id,'scjhsvg')
    a=Complaint.objects.filter(CONSUMER__AUTHUSER_id=id)
    l=[]
    for i in a:
        l.append({
            'complaint':i.Complaint,
            'date':i.Date,
            'status':i.Status,
            'reply':i.Reply,
        })
    print(l)
    return JsonResponse({'status':'ok','data':l})

def sendfeedback(request):
    id = request.POST['lid']
    feedback = request.POST['Feedback']
    obj=Feedback()
    obj.Feedback=feedback
    obj.Date=datetime.now().today()
    obj.CONSUMER=Consumer.objects.get(AUTHUSER_id=id)
    obj.save()
    return JsonResponse({'status':'ok'})
#
#
# def sendConnection_request(request):
#     id = request.POST['lid']
#     AddressProof = request.FILES['AddressProof']
#     IDProof = request.FILES['IDProof']
#     ConnectionType = request.POST['ConnectionType']
#
#     fs = FileSystemStorage()
#     date = datetime.now().strftime('%Y%m%d-%H%M%S') + '.jpg'
#     fs.save(date, AddressProof)
#     path = fs.url(date)
#
#     fs1 = FileSystemStorage()
#     date1 = datetime.now().strftime('%Y%m%d-%H%M%S') + '.jpg'
#     fs1.save(date,IDProof )
#     path1 = fs.url(date1)
#
#     aid = request.POST['aid']
#     obj=ConnectionRequest()
#     obj.AddressProof=path
#     obj.IDProof=path1
#     obj.ConnectionType=ConnectionType
#     obj.Status="pending"
#     obj.AppliedDate=datetime.now().today()
#     obj.CONSUMER=Consumer.objects.get(AUTHUSER_id=id)
#     obj.AREA=Area.objects.get(id=aid)
#     obj.save()
#     return JsonResponse({'status':'ok'})
#
def sendConnection_request(request):
    id = request.POST['lid']
    AddressProof = request.FILES['AddressProof']
    IDProof = request.FILES['IDProof']
    ConnectionType = request.POST['ConnectionType']
    aid = request.POST['aid']

    consumer = Consumer.objects.get(AUTHUSER_id=id)
    area = Area.objects.get(id=aid)

    # ✅ Only one request per AREA
    if ConnectionRequest.objects.filter(
            CONSUMER=consumer,
            AREA=area
    ).exists():
        return JsonResponse({'status': 'already_applied'})

    # File upload
    fs = FileSystemStorage()

    name1 = datetime.now().strftime('%Y%m%d-%H%M%S') + "_addr.jpg"
    file1 = fs.save(name1, AddressProof)
    path1 = fs.url(file1)

    name2 = datetime.now().strftime('%Y%m%d-%H%M%S') + "_id.jpg"
    file2 = fs.save(name2, IDProof)
    path2 = fs.url(file2)

    # Save
    obj = ConnectionRequest()
    obj.CONSUMER = consumer
    obj.AREA = area
    obj.ConnectionType = ConnectionType
    obj.AddressProof = path1
    obj.IDProof = path2
    obj.Status = "pending"
    obj.AppliedDate = datetime.now().date()
    obj.save()

    return JsonResponse({'status': 'ok'})
def viewallarea(request):
    a=Area.objects.all()
    l=[]
    for i in a:
        l.append({
            'id':i.id,
            'AreaName':i.AreaName,

        })
    print(l)
    return JsonResponse({'status':'ok','data':l})



def viewRequeststatus(request):
    lid = request.POST.get('lid')

    data = ConnectionRequest.objects.filter(
        CONSUMER__AUTHUSER_id=lid
    )

    result = []

    for i in data:
        result.append({
            'id': i.id,
            'date': i.AppliedDate.strftime("%Y-%m-%d"),
            'status': i.Status,
            'connection_type': i.ConnectionType,
            'area': i.AREA.AreaName,
            'address_proof': i.AddressProof,
            'id_proof': i.IDProof,
        })

    return JsonResponse({'status': 'ok', 'data': result})


def view_Approved_Request(request):
    lid = request.POST.get('lid')

    data = ConnectionRequest.objects.filter(
        CONSUMER__AUTHUSER_id=lid ,Status="approved"
    )

    result = []

    for i in data:
        result.append({
            'id': i.id,
            'date': i.AppliedDate.strftime("%Y-%m-%d"),
            'status': i.Status,
            'connection_type': i.ConnectionType,
            'area': i.AREA.AreaName,
            'address_proof': i.AddressProof,
            'id_proof': i.IDProof,
        })

    return JsonResponse({'status': 'ok', 'data': result})


def view_bill(request):
    conn_id = request.POST.get('conn_id')

    data = Billing.objects.filter(
        CONNECTIONREQUEST_id=conn_id
    )

    result = []

    for bill in data:
        result.append({
            'id': bill.id,
            'amount': bill.Amount,
            'bill_date': bill.BillDate.strftime("%Y-%m-%d"),
            'due_date': bill.DueDate.strftime("%Y-%m-%d"),
            'status': bill.Status,
            'CurrentReading': bill.CurrentReading,
        })

    return JsonResponse({'status': 'ok', 'data': result})

def viewsubadmin(request):
    id=request.POST['lid']
    print(id,'scjhsvg')
    a=ConnectionRequest.objects.filter(CONSUMER__AUTHUSER_id=id)
    l=[]
    for i in a:
        l.append({
            'complaint':i.Complaint,
            'date':i.Date,
            'status':i.Status,
            'reply':i.Reply,
        })
    print(l)
    return JsonResponse({'status':'ok','data':l})
from django.http import JsonResponse
from datetime import date
from .models import Billing, Payment

def make_payment(request):
    try:
        bill_id = request.POST['bill_id']

        bill = Billing.objects.get(id=bill_id)

        if bill.Status == 'paid':
            return JsonResponse({'status': 'already_paid'})

        obj = Payment()
        obj.BILL = bill
        obj.AmountPaid = bill.Amount
        obj.PaymentDate = date.today()
        obj.save()

        bill.Status = 'paid'
        bill.save()

        return JsonResponse({'status': 'ok'})

    except Exception as e:
        print("ERROR:", e)
        return JsonResponse({'status': 'error', 'msg': str(e)})



def viewpayment_history(request):
    id=request.POST['lid']
    print(id,'scjhsvg')
    a=Payment.objects.filter(BILL__CONNECTIONREQUEST__CONSUMER__AUTHUSER=id)
    l=[]
    for i in a:
        l.append({
            'id':i.id,
            'AmountPaid':i.AmountPaid,
            'PaymentDate':i.PaymentDate,
            'billamount':i.BILL.Amount,
        })
    print(l)
    return JsonResponse({'status':'ok','data':l})


def viewnotification(request):
    lid = request.POST['lid']

    consumer = Consumer.objects.get(AUTHUSER_id=lid)

    connection = ConnectionRequest.objects.filter(CONSUMER=consumer).first()

    notifications = Notification.objects.filter(
        SUBADMIN__AREA=connection.AREA
    )

    l = []
    for i in notifications:
        l.append({
            'id': i.id,
            'message': i.message,
            'date': i.Date.strftime("%Y-%m-%d"),
        })

    return JsonResponse({'status': 'ok', 'data': l})


def alert_noti(request):
    nid = request.POST.get('nid')

    # 🛠 Fix: handle null / empty
    if nid in [None, "", "null"]:
        nid = 0
    else:
        nid = int(nid)


    users = Notification.objects.filter(id__gt=nid)

    if users.exists():
        return JsonResponse({
            'status': 'ok',
            'message': users[0].message,
            'nid': users[0].id
        })
    else:
        return JsonResponse({'status': 'no'})