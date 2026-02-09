from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from employee.models import Employee
from employee.serializers import EmployeeSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from rest_framework.permissions import IsAuthenticated

class EmployeeView(viewsets.ModelViewSet):#get,post,get(id),put,delete
    permission_classes=[IsAuthenticated]
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


from django.contrib.auth.models import User
from employee.serializers import UserSerializer
class UserView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]#get,post,get(id),put,delete
    queryset = User.objects.all()
    serializer_class = UserSerializer

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        self.request.user.auth_token.delete()
        return Response({'message':'logout successful'},status=status.HTTP_200_OK)
