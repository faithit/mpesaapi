from django.shortcuts import render
from django_daraja.mpesa.core import MpesaClient
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
def index(request):
    return render(request,'index.html')
def pay(request):
     return render(request,'pay.html')
def lipa_na_mpesa_online(request):
    if  request.method=="POST":
        phone_number=request.POST[("phone")]
        amount=int(request.POST[("amount")])
        account_reference="MIT"
        transcation_desc="payment of reference"
        callback_url="https://django-ecommerce-3lms.onrender.com/callback"
        cl=MpesaClient()
        response=cl.stk_push(phone_number,amount,account_reference, transcation_desc,callback_url)
        return HttpResponse("payment successfull",response)
    return HttpResponse("invalid request")

@csrf_exempt
def callback(request):
    if request.method == 'POST':
       data=request.POST
       print("callback data",data)
       return JsonResponse({"status":"success"})
    return JsonResponse({"status":"Invalid request"})

