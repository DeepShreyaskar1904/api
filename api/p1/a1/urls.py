#
# from django.contrib import admin
# from django.urls import path,include
# from .views import *
#
# urlpatterns = [
#    path('',api)
# # ]
# from django.urls import path
# from .views import api
#
# urlpatterns = [
#     path("", api),
# ]
from django.urls import path
from .views import api, home

urlpatterns = [
    path("", home),        # frontend page
    path("predict/", api), # ML API
]
