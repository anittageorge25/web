from django.shortcuts import redirect, render
from main.models import *
from django.http import HttpResponse, HttpResponseRedirect
from django.core.files.storage import FileSystemStorage


from django.contrib.sessions.models import Session
from django.utils import timezone

from django.contrib.auth import authenticate
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required,user_passes_test
from datetime import date,datetime 

from django.conf import settings
from django.core.mail import send_mail
import random

from razorpay import Client
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy

# Create your views here.

################################################# Start Public #############################################################

def index(request):
    view_arts=arts.objects.all().order_by('arts_id').reverse()
    if 's_art' in request.POST:
        art_name=request.POST['art_name']
        view_arts=arts.objects.filter(arts_name=art_name).order_by('arts_id').reverse()
    return render(request,'index.html',{'view_arts':view_arts})

def login_form(request):
    view_arts=arts.objects.all().order_by('arts_id').reverse()
    if 's_art' in request.POST:
        art_name=request.POST['art_name']
        view_arts=arts.objects.filter(arts_name=art_name).order_by('arts_id').reverse()
        
    else:
        if request.method=='POST':
            uname=request.POST['uname']
            passw=request.POST['passw']
            print(uname)
            try:
                lg=login.objects.get(username=uname,password=passw)
                print(lg)
                request.session['login_id']=lg.pk
                if lg.usertype == 'admin':
                    
                    return HttpResponse("<script>alert('Login Success');window.location='/admin_index'</script>")
                elif lg.usertype == 'user':
                    uu=user.objects.get(login_id=request.session['login_id'])
                    print(uu.pk)
                    request.session['user_id']=uu.pk
                    return HttpResponse("<script>alert('Login Success');window.location='user_home'</script>")
            except:
                return HttpResponse("<script>alert('Invalid Username Or Password');window.location='logi'</script>")

    return render(request,'login.html',{'view_arts':view_arts})

def user_registration(request):
    view_arts=arts.objects.all().order_by('arts_id').reverse()
    if 's_art' in request.POST:
        art_name=request.POST['art_name']
        view_arts=arts.objects.filter(arts_name=art_name).order_by('arts_id').reverse()
        
    else:
        if request.method=='POST':
            fname=request.POST['fname']
            lname=request.POST['lname']
            place=request.POST['place']
            phone=request.POST['phone']
            pin=request.POST['pin']
            email=request.POST['email']
            passw=request.POST['passw']
            address=request.POST['address']

            lo=login.objects.filter(username=email)
            if lo:
                return HttpResponse("<script>alert('Username Already Exist. ');window.location='/user_registration'</script>")
            else:
                lg=login(username=email,password=passw,usertype='pending')
                lg.save()
                user_account=user(address=address,fname=fname,lname=lname,place=place,phone=phone,email=email,pincode=pin,user_description='0',login=lg)
                user_account.save()
                subject = 'Confirmation Link'
                message = f"Sir/Madam,\n Your <a href=http://127.0.0.1:8000/acceptcustomer_username/{lg.login_id}>verify</a>"
                email_from = settings.EMAIL_HOST_USER
                recipient_list = [email, ]
                send_mail( subject, message, email_from, recipient_list )
                msg="user created"
                return HttpResponse("<script>alert('User created ');window.location='/logi'</script>")
    return render(request,'user_registration.html',{'view_arts':view_arts})


############################################### START ADMIN #######################################################

def admin_index(request):
    import datetime
    dd=datetime.datetime.now().strftime ("%Y-%m-%d")

    tb=booking.objects.all()
    from collections import defaultdict
    from dateutil import parser

    day_counts = defaultdict(int)
    print("####################")
    print(tb)
    print("#########################")
    if tb:
        for i in tb:
            # print(i.date)
          
            date_str = i.date
            date_obj = datetime.datetime.strptime(date_str, '%Y-%m-%d')
            day_of_week = date_obj.strftime('%A')

            # print(day_of_week)
            day_counts[day_of_week] += 1
    count_list = []
    for day_of_week in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']:
        count_list.append(day_counts[day_of_week])
        
    print(count_list)

    return render(request,'admin_index.html',{'count_list':count_list})


def admin_view_artist(request):
    q=user.objects.all()
    return render(request,'admin_view_artist.html',{'q':q})


def admin_view_profile(request):
    pro=profile.objects.all()
    print(pro)
    return render(request,'admin_add_profile.html',{'pro':pro})

def admin_add_profile(request):
    pro=profile()

    if 'add_pro' in request.POST:
        name=request.POST['name']
        place=request.POST['place']
        phone=request.POST['phone']
        email=request.POST['email']
     
        pro.name=name
        pro.place=place
        pro.phone=phone
        pro.email=email
        pro.save()
        return HttpResponse("<script>alert('Successfully Added');window.location='/admin_view_profile'</script>")

    if 'edit_pro' in request.POST:
        pro_id=request.POST['pro_id']
        name=request.POST['name']
        place=request.POST['place']
        phone=request.POST['phone']
        email=request.POST['email']
        
        pro=profile.objects.get(pk=pro_id)
        pro.name=name
        pro.place=place
        pro.phone=phone
        pro.email=email
        pro.save()
        return HttpResponse("<script>alert('Successfully Added');window.location='/admin_view_profile'</script>")

    return render(request,'admin_add_profile.html')

def admin_manage_category(request):
    if 'add_cat' in request.POST:
        cname=request.POST['cname']
        cat=category(category_name=cname)
        cat.save()
        return HttpResponse("<script>alert('Successfully Added');window.location='/admin_manage_category'</script>")
    view_cat=category.objects.all().order_by('category_id').reverse()

    if 'cat_id' in request.GET:
        cat_id=request.GET['cat_id']
        lc=category.objects.get(category_id=cat_id)
        lc.delete()
        return HttpResponse("<script>alert('Successfully Removed..');window.location='/admin_manage_category'</script>")

    return render(request,'admin_manage_category.html',{'view_cat':view_cat})


def edit_category(request,category_id):
    ec=category.objects.get(category_id=category_id)
    if 'update_cat' in request.POST:
        cname=request.POST['cname']
        ec.category_name=cname
        ec.save()
        return HttpResponse("<script>alert('Successfully Updated');window.location='/admin_manage_category'</script>")
    view_cat=category.objects.all().order_by('category_id').reverse()

    
    return render(request,'admin_manage_category.html',{'view_cat':view_cat,'ec':ec})

  
def admin_manage_arts(request):
    view_cat=category.objects.all()

    view_size=size_det.objects.all()
    if 'add_arts' in request.POST:
        cat_id=request.POST['cat_id']
        aname=request.POST['aname']
        image=request.FILES['aimage']
        fs=FileSystemStorage()
        fn=fs.save(image.name,image)
        aamount=request.POST['aamount']
        size=request.POST['size']
        des=request.POST['des']

        art=arts(arts_name=aname,image=fn,amount=aamount,a_description=des,category_id=cat_id,size_det_id=size)
        art.save()
        return HttpResponse("<script>alert('Successfully Added');window.location='/admin_manage_arts'</script>")
    view_art=arts.objects.all().order_by('arts_id').reverse()

    if 'e_arts_id' in request.GET:
        e_arts_id=request.GET['e_arts_id']
        e_view_art=arts.objects.filter(pk=e_arts_id)
        view_size=size_det.objects.all()
        view_art=arts.objects.all().order_by('arts_id').reverse()
    
        if 'edit_arts' in request.POST:
            print("###################################")
            

            try:
                e_view_art=arts.objects.get(pk=e_arts_id)
                aname=request.POST['aname']
                image=request.FILES['aimage']
                fs=FileSystemStorage()
                fn=fs.save(image.name,image)
                aamount=request.POST['aamount']
                des=request.POST['des']
                
                e_view_art.image=fn
                e_view_art.amount=aamount
                e_view_art.a_description=des
                e_view_art.arts_name=aname
                e_view_art.save()

                

                return HttpResponse("<script>alert('Successfully Updated');window.location='/admin_manage_arts'</script>")
            except:
                e_view_art=arts.objects.get(pk=e_arts_id)
                aname=request.POST['aname']
                
                aamount=request.POST['aamount']
                des=request.POST['des']
                
                e_view_art.amount=aamount
                e_view_art.a_description=des
                e_view_art.arts_name=aname
                e_view_art.save()

                return HttpResponse("<script>alert('Successfully Updated');window.location='/admin_manage_arts'</script>")
        return render(request,'admin_manage_arts.html',{'e_view_art':e_view_art,'view_size':view_size,'view_art':view_art})
        
  
    return render(request,'admin_manage_arts.html',{'view_cat':view_cat,'view_art':view_art,'view_size':view_size})



def admin_manage_size(request):
    if 'add_size' in request.POST:
        size_d=request.POST['size_d']

        siz=size_det(size_details=size_d,amount='0')
        siz.save()
        return HttpResponse("<script>alert('Successfully Added');window.location='/admin_manage_size'</script>")
    view_size_det=size_det.objects.all().order_by('size_det_id').reverse()

    if 'e_size_id' in request.GET:
        e_size_id=request.GET['e_size_id']
        e_view_size=size_det.objects.filter(pk=e_size_id)
        
    
        if 'update_size' in request.POST:
            print("###################################")
            size_d=request.POST['size_d']
            e_view_size=size_det.objects.get(pk=e_size_id)
            e_view_size.size_details=size_d
            e_view_size.amount='0'
            e_view_size.save()
            return HttpResponse("<script>alert('Successfully Updated');window.location='/admin_manage_size'</script>")
        return render(request,'admin_manage_size.html',{'e_view_size':e_view_size})
    
  
    return render(request,'admin_manage_size.html',{'view_size_det':view_size_det})



def admin_add_art_works(request):
    if 'add_art_works' in request.POST:
        image=request.FILES['aimage']
        fs=FileSystemStorage()
        fn=fs.save(image.name,image)

        art_works=artworks(uploadimage=fn)
        art_works.save()
        return HttpResponse("<script>alert('Successfully Added');window.location='/admin_add_art_works'</script>")
    view_art_works=artworks.objects.all().order_by('artworks_id').reverse()
  
    return render(request,'admin_add_art_works.html',{'view_art_works':view_art_works})



def admin_view_bookings(request):
    view_bookings=booking.objects.all().order_by('booking_id').reverse()
    return render(request,'admin_view_bookings.html',{'view_bookings':view_bookings})


def admin_view_review(request,bk_id,art_name):
    view_rev=review.objects.filter(booking_id=bk_id)
    return render(request,'admin_view_review.html',{'view_rev':view_rev,'art_name':art_name})


def admin_view_complaints(request):
    view_cmp=complaint.objects.all().order_by('complaint_id').reverse()
    j=0
    for i in range(1,len(view_cmp)+1):
        print('submit'+str(i))
        if 'submit'+str(i) in request.POST:
            replay=request.POST['replay'+str(i)]
            print(replay)
            print(j)
            print(view_cmp[j].pk)
            view_cmp_r=complaint.objects.get(complaint_id=view_cmp[j].pk)
            view_cmp_r.reply=replay
            view_cmp_r.save()
            
            return HttpResponse("<script>alert('Successfully Send..');window.location='/admin_view_complaints'</script>")	
        j=j+1
    return render(request,'admin_view_complaints.html',{'view_cmp':view_cmp})


def admin_view_cust_booking(request):
    view_cust_bookings=request_det.objects.all().order_by('request_det_id').reverse()
    j=0
    for i in range(1,len(view_cust_bookings)+1):
        print('submit'+str(i))
        if 'submit'+str(i) in request.POST:
            amount=request.POST['amount'+str(i)]
            print(amount)
            print(j)
            print(view_cust_bookings[j].pk)
            view_cust_r=request_det.objects.get(request_det_id=view_cust_bookings[j].pk)
            view_cust_r.amount=amount
            view_cust_r.status="Accepted"
            view_cust_r.save()
            
            return HttpResponse("<script>alert('Successfully Send..');window.location='/admin_view_cust_booking'</script>")	
        j=j+1
    return render(request,'admin_view_cust_booking.html',{'view_cust_bookings':view_cust_bookings})


############################################### END ADMIN #######################################################
############################################### START USER #######################################################


def user_home(request):
    lid=request.session['login_id'] 
    q=user.objects.filter(login_id=lid)
    if q:
        name=q[0].fname+" "+q[0].lname
    view_artworks=artworks.objects.all()
    view_arts=arts.objects.all()
    cate=category.objects.all()
    if 'search' in request.POST:
        s_art_name=request.POST['s_art_name']
        view_arts=arts.objects.filter(arts_name=s_art_name)
    if 'filter_cat' in request.POST:
        cat_id=request.POST['cat_id']
        view_arts=arts.objects.filter(category_id=cat_id)

    not_availabile = []
    for j in view_arts:
        booked = booking.objects.filter(arts=j).exists()
        if booked:
            not_availabile.append(j)
        print(not_availabile)
    return render(request,'user_home.html',{'view_artworks':view_artworks,'view_arts':view_arts,'cate':cate,'name':name,'booked':not_availabile})



def user_view_art(request,art_id):
    view_arts=arts.objects.filter(pk=art_id)
    view_pro=profile.objects.all()
    view_all_arts=arts.objects.all()
    return render(request,'user_view_art.html',{'view_pro':view_pro,'view_arts':view_arts,'view_all_arts':view_all_arts})


def user_book_art(request,art_id):
    view_arts=arts.objects.filter(pk=art_id)
    siz=size_det.objects.all()
    view_all_arts=arts.objects.all()
   

    if 'buy_art' in request.POST:
        size_id=request.POST['size_id']
        x = size_id.split("-")
        print(x[0])
        tamount=request.POST['tamount']
        import datetime
        dd=datetime.datetime.now().strftime ("%Y-%m-%d")
        print(dd)
        
        bking=booking(amount=tamount,date=dd,status='Pending',arts_id=art_id,size_det_id=x[0],user_id=request.session['user_id'])
        bking.save()
        print("******************")
        print(bking.pk)
        request.session['bk_id']=bking.pk
        print("******************")
        # return HttpResponse("<script>alert('Successfully Added');window.location='/user_make_payment'</script>")
        return HttpResponseRedirect("/user_make_payment/%s/%s/booking_ty"%(request.session['bk_id'],tamount))
        
    return render(request,'user_book_art.html',{'siz':siz,'view_arts':view_arts,'view_all_arts':view_all_arts})






def user_view_my_bookings(request):
    all_bookings=booking.objects.filter(user_id=request.session['user_id']).order_by('booking_id').reverse()

    return render(request,'user_view_my_bookings.html',{'all_bookings':all_bookings})


def user_add_review(request,bid):
    import datetime
    dd=datetime.datetime.now().strftime ("%Y-%m-%d")
    print(dd)
    view_rev=""
    try:
        view_rev=review.objects.get(booking_id=bid,review_type="Booking")
        print(view_rev)
    except:
        if 'add_review' in request.POST:
            rating=request.POST['rating']
            rev_des=request.POST['rev_des']
        
            rev=review(booking_id=bid,review_type='Booking',rate=rating,review_des=rev_des,date=dd)
            rev.save()
            return HttpResponse("<script>alert('Successfully Added');window.location='/user_home'</script>")
    return render(request,'user_add_review.html',{'view_rev':view_rev})



def user_send_complaint(request):
    import datetime
    dd=datetime.datetime.now().strftime ("%Y-%m-%d")
    print(dd)
    view_comp=complaint.objects.filter(user_id=request.session['user_id'])
    if 'send_cmp' in request.POST:
        cmp_des=request.POST['cmp_des']
        cmp=complaint(complaint_des=cmp_des,reply='Pending',user_id=request.session['user_id'],date=dd)
        cmp.save()
        return HttpResponse("<script>alert('Successfully Send');window.location='/user_send_complaint'</script>")

    
    return render(request,'user_send_complaint.html',{'view_comp':view_comp})



def user_send_customized_order(request):
    lid=request.session['login_id']

    q=user.objects.get(login_id=lid)
    from datetime import date,datetime
    today = date.today()

    siz=size_det.objects.all()
    cat=category.objects.all()
    if 'cust_book' in request.POST:
        caption=request.POST['caption']
        des=request.POST['des']

        edate=request.POST['edate']
        frame=request.POST['frame']
        image=request.FILES['image']
        fs=FileSystemStorage()
        fn=fs.save(image.name,image)

        cat_id=request.POST['cat_id']
        size_id=request.POST['size_id']
        x = size_id.split("-")
        print(x[0])

        import datetime
        dd=datetime.datetime.now().strftime ("%Y-%m-%d")
        print(dd)
        cust_bk=request_det(image=fn,caption=caption,amount='NA',date=dd,status='Pending',description=des,delivery_date=edate,frame=frame,category_id=cat_id,size_det_id=x[0],user_id=request.session['user_id'])
        cust_bk.save()
        return HttpResponse("<script>alert('Successfully Send');window.location='/user_send_customized_order'</script>")

    view_cust_book=request_det.objects.filter(user_id=request.session['user_id']).order_by('request_det_id').reverse()
    
    return render(request,'user_send_customized_order.html',{'siz':siz,'cat':cat,'view_cust_book':view_cust_book,'today':str(today)})




def user_make_cust_payment(request,id,tamount):
    print("hhhhhhhhhhhhhh",id)
    print("tttt",tamount)
    import datetime
    dd=datetime.datetime.now().strftime ("%Y-%m-%d")
    print(dd)
    bb=request_det.objects.get(pk=id)
    if 'pay_art' in request.POST:
        pa=payment(booking_id=id,booking_type='Customized Booking',amount=tamount,date=dd)
        pa.save()
        bb.status='Paid'
        bb.save()
        return HttpResponse("<script>alert('Successfully Paid');window.location='/user_send_customized_order'</script>")

    return render(request,'user_make_cust_payment.html',{'tamount':tamount,'ids':id})



def user_add_cust_review(request,bid):
    import datetime
    dd=datetime.datetime.now().strftime ("%Y-%m-%d")
    print(dd)
    view_rev=review.objects.filter(booking_id=bid)
    print(view_rev)
    if 'add_review' in request.POST:
        rating=request.POST['rating']
        rev_des=request.POST['rev_des']
       
        rev=review(booking_id=bid,review_type='Customized Booking',rate=rating,review_des=rev_des,date=dd)
        rev.save()
        return HttpResponse("<script>alert('Successfully Added');window.location='/user_send_customized_order'</script>")
    return render(request,'user_add_cust_review.html',{'view_rev':view_rev})



def user_update_profile(request):
    lid=request.session['login_id'] 
    q=user.objects.get(login_id=lid)
    if q:
        name=q.fname+" "+q.lname
        print("****************",name)

    if request.method=="POST":
        address=request.POST['address']
        pl=request.POST['pl']
        ph=request.POST['ph']
        em=request.POST['em']
        pin=request.POST['pin'] 
        aself=request.POST['aself']
        q.place=pl 
        q.phone=ph 
        q.email=em 
        q.pincode=pin 
        q.user_description=aself 
        q.address=address
        q.save()
        return HttpResponse("<script>alert('Successfully Updated');window.location='/user_update_profile'</script>")
    return render(request,'user_update_profile.html',{'q':q})
############################################### END USER #######################################################


def logoutt(request):
    logout(request)
    return render(request,"login.html")


# def logoutt(request):
#     logout(request)
#     request.session.set_expiry(0) # Set session to expire immediately
#     return HttpResponse("<script>alert('Logout');window.location='/'</script>")

def admin_update_order_status(request,id):
    q=booking.objects.get(booking_id=id)
    if q:
        q.status='delivered'
        q.save()
    return HttpResponse("<script>alert('Updated');window.location='/admin_view_bookings'</script>")
    



def forgot(request):
    if request.method=="POST":
        unamee=request.POST['uname']
        phone=request.POST['ph']
        ob=login.objects.get(username=unamee)
        print("###################################")
        print(ob)
        if ob:
            request.session['llid']=ob.pk
            ob1=user.objects.filter(phone=phone,login_id=ob.pk)
            if ob1: 
                import random
                number = random.randint(1111,9999)
                request.session['otp']=number
                print(number)        
                for i in ob1:
                    print(i.email)
                    subject = 'One Time Password'
                    message = f"sir,\n One Time Password :"+ str(number)
                    email_from = settings.EMAIL_HOST_USER
                    recipient_list = [unamee, ]
                    send_mail( subject, message, email_from, recipient_list )
                        
                    return HttpResponse('''<script>alert("mail sended");window.location='otp'</script>''')   
            else:
                return HttpResponse('''<script>alert("Invalid Details");window.location='/loginss'</script>''') 
    return render(request,'forgotpass.html')  



def otp(request):
    # print("##############")
    if request.method=="POST":
        otpnum=int(request.POST['otpp'])
        # print("SSSS : ",otpnum)

        ottp=int(request.session['otp'])
        # print("*****************")
        # print("UUUUUUUUUUU",ottp)
        if ottp==otpnum:
            # print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            return HttpResponse('''<script>alert("Success");window.location='newpas'</script>''') 

    return render(request, 'optmsg.html') 


def newpas(request):
    lo=login.objects.get(pk=request.session['llid'])
    if request.method=="POST":
        npass=request.POST['passw']
        cpass=request.POST['cpassw']
       
        lo.password=npass
        lo.save()
        return HttpResponse('''<script>alert("confirm");window.location='/logi'</script>''')   
    return render(request, 'newpass.html')  

def acceptcustomer_username(request,id):
    cus=login.objects.get(login_id=id)
    cus.usertype='user'
    cus.save()
    return HttpResponse("<script>alert('Verified');window.location='/logi'</script>")





########################################## BOOKING PAYMENT ###################################################



def user_make_payment(request,id,tamount,paytype):
    print("___________________________ ",paytype)
    import datetime
    today=datetime.datetime.now().strftime ("%Y-%m-%d")
    print(today)
    print(">>>>>>>>>>>>>>>>",tamount)
    tot=float(tamount)
    print(type(tot))
    request.session['id']=id
    request.session['total']=tamount
    request.session['paytype']=paytype



    if request.method=="POST":
        amount = tot
        currency="INR"

            # Create Razorpay client object

        razorpay_client = Client(auth=("rzp_test_myOF7jDpkIqeD0", "lGAkCY9inaIl4fS1apPqP7Gi"))

            # Create a payment
        order = razorpay_client.order.create({
            "amount": amount,
            "currency": currency,
            'receipt': 'receipt_id'
        })

        # Get the order ID
        order_id = order['id']
        print(order_id)
        if paytype == "cust_payment":
            s=request_det.objects.get(request_det_id=id)
            if s:
                s.status='Paid'
                s.save() 
            obj=payment(amount=amount,date=today,booking_id=id,booking_type='Customized Booking')
            obj.save()
        if paytype == "booking_ty":
            import datetime
            dd=datetime.datetime.now().strftime ("%Y-%m-%d")
            s=booking.objects.get(booking_id=id)
            if s:
                s.status='Paid'
                s.save() 
             
            obj=payment(booking_id=id,booking_type='Booking',amount=amount,date=dd)
            obj.save()
        return HttpResponse("<script>alert('Payment Completed....!!!');window.location='/user_home';</script>")
   
    ss={}
   
    ss['total']=tot
    return render(request,'user_make_payment.html',{'total':tot,'id':id})



def rpay(request):
    print("Haiiiiiiiii")
    
    return HttpResponse("<script>alert('Payment Completed....!!!');window.location='/user_payment_complete';</script>")
   

def user_payment_complete(request,id):

    import datetime
    dd=datetime.datetime.now().strftime ("%Y-%m-%d")

    # print(order_id)
    request.session['id']
    request.session['total']
    if request.session['paytype'] == "cust_payment":
        s=request_det.objects.get(request_det_id=id)
        if s:
            s.status='Paid'
            # s.order_id=order_id
            s.save() 
            obj=payment(amount=request.session['total'],date=dd,booking_id=request.session['id'],booking_type='Customized Booking')
            obj.save()
    if request.session['paytype'] == "booking_ty":
        s=booking.objects.get(booking_id=id)
        if s:
            s.status='Paid'
            # s.order_id=order_id
            s.save() 
            obj=payment(amount=request.session['total'],date=dd,booking_id=request.session['id'],booking_type='Booking')
            obj.save()
   
    return HttpResponse("<script>alert('Payment Completed....!!!');window.location='/user_home';</script>")


################################################### END ####################################################


def  user_add_to_wishlist(request,arts_id): 
    import datetime
    dd=datetime.datetime.now().strftime ("%Y-%m-%d")
    wis=wishlist.objects.filter(arts_id=arts_id,user_id=request.session['user_id'])
    if not wis:
        ww=wishlist(user_id=request.session['user_id'],arts_id=arts_id)
        ww.save()
        
        return HttpResponseRedirect("/user_view_art/%s"%arts_id)
    else:
        
        return HttpResponseRedirect("/user_view_art/%s"%arts_id)
        

def  user_view_wishlist(request): 
    all_bookings=wishlist.objects.filter(user_id=request.session['user_id'])
   
    return render(request,'user_view_wishlist.html',{'all_bookings':all_bookings})


def  user_view_about_us(request): 
    all_bookings=""
    try:
        all_bookings=profile.objects.get()
    except:
        pass
   
    return render(request,'user_view_about_us.html',{'q':all_bookings})