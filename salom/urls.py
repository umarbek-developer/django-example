from django.urls import path
from .views import salom_page, kiyimlar_page, komputer_page, telefon_page

urlpatterns = [
    path('', salom_page, name='salom'),
    path('kiyimlar/', kiyimlar_page, name='kiyimlar'),
    path('komputer/', komputer_page, name='komputer'),
    path('telefon/', telefon_page, name='telefon'),
]