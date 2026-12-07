from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from testapp.models import Employee
from testapp.serializers import EmployeeSerializer

from testapp.pagination import MyPagination




class EmployeeListView(generics.ListAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    pagination_class = MyPagination


