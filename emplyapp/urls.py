from django.urls import path
from .views import home,admins,sign,emplydata,logins,logouts,update,update_value,delete,delete_value,select,search,about,attendence,performance,performance_value,overall_performance,display
urlpatterns=[
    path('home',home),
    path('admins',admins),
    path('sign',sign),
    path('emplydata',emplydata),
    path('logins',logins),
    path('logouts',logouts),
    path('update',update),
    path('update_value/<id>',update_value),
    path('delete',delete),
    path('delete_value/<id>',delete_value),
    path('select',select),
    path('search',search),
    path('about',about),
    path('attendence',attendence),
    path('performance',performance),
    path('performance_value/<id>',performance_value),
    path('overall_performance',overall_performance),
    path('display',display)
]