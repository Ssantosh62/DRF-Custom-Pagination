# DRF-Custom-Pagination
Implementation of Custom Pagination in Django REST Framework using PageNumberPagination.

Django REST Framework - Custom Pagination
This project demonstrates Custom Pagination in Django REST Framework using PageNumberPagination.

Features
Custom page query parameter using page_query_param.
Dynamic page size using page_size_query_param.
Maximum page size restriction using max_page_size.
Navigate directly to the last page using last_page_strings.
Pagination Configuration

python
from rest_framework.pagination import PageNumberPagination

class MyPagination(PageNumberPagination):
    page_size = 20
    page_query_param = 'mypage'
    page_size_query_param = 'num'
    max_page_size = 15
    last_page_strings = ('endpage',)
API Examples
1. Default Pagination


http
GET /api/?mypage=1
2. Custom Page Number


http
GET /api/?mypage=3
3. Dynamic Page Size


http
GET /api/?mypage=3&num=10
4. Maximum Page Size


http
GET /api/?mypage=1&num=50
Maximum 15 records will be returned.

5. Navigate to Last Page


http
GET /api/?mypage=endpage&num=10

Technologies Used
Python
Django
Django REST Framework
SQLite

Author
Santosh Kumar
Author
Your Name
