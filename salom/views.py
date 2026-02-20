from django.shortcuts import render

def salom_page(request):
    return render(request, 'salom.html')



def komputer_page(request):
    return render(request, 'komputer.html')


def telefon_page(request):
    return render(request, 'telefon.html')


def kiyimlar_page(request):
    return render(request, 'kiyimlar.html')

