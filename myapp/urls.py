"""
URL configuration for jalanidhi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from myapp import views

urlpatterns = [
    path('login_get/', views.login_get),
    path('login_post/', views.login_post),


    path('changepassword_get/', views.changepassword_get),
    path('changepassword_post/', views.changepassword_post),


    path('sendreply_get/<id>', views.sendreply_get),
    path('sendreplay_post/', views.sendreplay_post),
    path('viewcomplaint_get/', views.viewcomplaint_get),

    path('viewConsumer_get/', views.viewConsumer_get),
    path('viewFeedback_get/', views.viewFeedback_get),
    path('viewconnectionRequests_get/', views.viewconnectionRequests_get),
    path('admin_home_get/', views.admin_home_get),

    # MANAGE SUBADMIN

    path('Add_Subadmin_get/', views.Add_Subadmin_get),
    path('Add_Subadmin_post/', views.Add_Subadmin_post),
    path('edit_Subadmin_get/<id>', views.edit_Subadmin_get),
    path('edit_Subadmin_post/', views.edit_Subadmin_post),
    path('viewSubadmin_get/', views.viewSubadmin_get),
    path('delete_subadmin/<id>', views.delete_subadmin),

    # MANAGE AREA

    path('view_Area_get/', views.view_Area_get),
    path('add_Area_get/', views.add_Area_get),
    path('add_Area_post/', views.add_Area_post),
    path('edit_Area_get/<id>', views.edit_Area_get),
    path('edit_Area_post/', views.edit_Area_post),
    path('delete_area/<id>', views.delete_area),

    path('logout_get/', views.logout_get),


    # SUBADMIN


    path('subadmin_home_get/', views.subadmin_home_get),
    path('subchangepassword_get/', views.subchangepassword_get),
    path('subchangepassword_post/', views.subchangepassword_post),
    path('viewprofile/', views.viewprofile),
    path('view_ConnectionReq/', views.view_ConnectionReq),
    path('view_approve_ConnectionReq/', views.view_approve_ConnectionReq),
    path('view_rejected_ConnectionReq/', views.view_rejected_ConnectionReq),
    path('approve_ConnectionReq/<id>', views.approve_ConnectionReq),
    path('rejected_ConnectionReq/<id>', views.rejected_ConnectionReq),
    path('view_payment_status/', views.view_payment_status),
    path('sendNotifications_get/', views.sendNotifications_get),
    path('sendNotifications_post/', views.sendNotifications_post),
    path('view_notification/', views.view_notification),
    path('Addbill_get/<id>', views.Addbill_get),
    path('add_Bill_post/', views.add_Bill_post),
    path('view_Bill/<id>', views.view_Bill),
    path('delete_bill/<id>', views.delete_bill),
    path('delete_noti/<id>', views.delete_noti),
    path('view_consumer_details/<id>', views.view_consumer_details),
    path('make_payment/', views.make_payment),
    path('forgetpassword_get/', views.forgetpassword_get),
    path('forgetpassword_post/', views.forgetpassword_post),


    # CONSUMER


    path('user_signup_post/', views.user_signup_post),
    path('user_login_post/', views.user_login_post),
    path('user_view_profile/', views.user_view_profile),
    path('user_editprofile_post/', views.user_editprofile_post),
    path('userchangepassword/', views.userchangepassword),
    path('viewreply/', views.viewreply),
    path('sendcomplaint/', views.sendcomplaint),
    path('sendfeedback/', views.sendfeedback),
    path('viewallarea/', views.viewallarea),
    path('sendConnection_request/', views.sendConnection_request),
    path('viewRequeststatus/', views.viewRequeststatus),
    path('view_Approved_Request/', views.view_Approved_Request),
    path('view_bill/', views.view_bill),
    path('viewnotification/', views.viewnotification),
    path('viewpayment_history/', views.viewpayment_history),
    path('alert_noti/', views.alert_noti),
]
