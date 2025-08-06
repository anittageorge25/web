"""art_gallery URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('', views.index,name='index'),
    path('logi', views.login_form,name='login'),
    path('user_registration',views.user_registration,name='user_registration'),

    path('admin_index',views.admin_index,name='admin_index'),
    path('admin_view_profile',views.admin_view_profile,name='admin_view_profile'),
    path('admin_add_profile',views.admin_add_profile,name='admin_add_profile'),
    path('admin_view_bookings',views.admin_view_bookings,name='admin_view_bookings'),

    path('admin_manage_category',views.admin_manage_category,name='admin_manage_category'),
    path('admin_manage_arts',views.admin_manage_arts,name='admin_manage_arts'),
    path('admin_manage_size',views.admin_manage_size,name='admin_manage_size'),
    path('admin_add_art_works',views.admin_add_art_works,name='admin_add_art_works'),

    path('admin_view_review/<bk_id>/<art_name>',views.admin_view_review,name='admin_view_review'),
    path('admin_view_complaints',views.admin_view_complaints,name='admin_view_complaints'),
    path('admin_view_cust_booking',views.admin_view_cust_booking,name='admin_view_cust_booking'),
    
    

    path('forgot',views.forgot), 
    path('newpas',views.newpas),  
    path('otp',views.otp,name='otp'),
    path('acceptcustomer_username/<id>',views.acceptcustomer_username),
    

    
   
    path('user_home',views.user_home,name='user_home'),
    path('user_view_art/<art_id>',views.user_view_art,name='user_view_art'),
    path('user_book_art/<art_id>',views.user_book_art,name='user_book_art'),
    path('user_make_payment/<id>/<tamount>/<paytype>',views.user_make_payment,name='user_make_payment'),
    path('user_view_my_bookings',views.user_view_my_bookings,name='user_view_my_bookings'),
    path('user_add_review/<bid>',views.user_add_review,name='user_add_review'),
    path('user_send_complaint',views.user_send_complaint,name='user_send_complaint'),
    
    
    path('user_send_customized_order',views.user_send_customized_order,name='user_send_customized_order'),
    path('user_make_cust_payment/<id>/<tamount>',views.user_make_cust_payment,name='user_make_cust_payment'),
    path('user_add_cust_review/<bid>',views.user_add_cust_review,name='user_add_cust_review'),

    path('user_update_profile',views.user_update_profile),
    path('admin_view_artist',views.admin_view_artist),
    path('admin_update_order_status/<id>',views.admin_update_order_status),
    path('logoutt',views.logoutt,name='logoutt'),


    path('edit_category/<category_id>',views.edit_category,name='edit_category'),

    path('rpay', views.rpay,name='rpay'),
    path('user_payment_complete/<id>', views.user_payment_complete,name='user_payment_complete'),
    

    path('user_add_to_wishlist/<arts_id>',views.user_add_to_wishlist,name="user_add_to_wishlist"),
    path('user_view_wishlist',views.user_view_wishlist,name="user_view_wishlist"),
    path('user_view_about_us',views.user_view_about_us,name="user_view_about_us"),
    
    

   


]
