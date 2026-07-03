from django.urls import path
from .views import Employeeview



urlpatterns=[
    path('dumemploy/',Employeeview.as_view()),
    path('dumemploy/<int:id>',Employeeview.as_view())
    
]