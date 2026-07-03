from django.shortcuts import render
from .models import Employee
from .serializer import Employeeserializer
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.

class Employeeview(APIView):
    def post(self,request):
        data=request.data
        serializer=Employeeserializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status":'success','data':serializer.data})
        else:
            return Response({'status':'failed','data':'error'})      
    
    def get(self,request,id=None):
        if id:
            data=Employee.objects.get(id=id)
            serializer=Employeeserializer(data)
            return Response({'status':'success','data':serializer.data})
        else:
            data=Employee.objects.all()
            serializer=Employeeserializer(data,many=True)
            return Response({'status':'success','data':serializer.data})
    
    def patch(self,request,id=None):
        item=Employee.objects.get(id=id)
        data=request.data
        serializer=Employeeserializer(item,data=data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'data':serializer.data})
        else:
            return Response({'data':'error'})
        
    def delete(self,request,id=None):
        Employee.objects.get(id=id).delete()
        return Response({'status':'success','data':'deleted'})
        



