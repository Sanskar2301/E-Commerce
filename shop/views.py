from django.shortcuts import render
from django.http import HttpResponse
from .models import Product,Contact,Order,OrderUpdate
from django.http import JsonResponse
import json
from math import ceil
from django.db.models import Q
def index(request):
    #products=Product.objects.all()
    allprods=[]
    catprods=Product.objects.values("category","id")
    cats={item["category"] for item in catprods}
    for cat in cats:
        prod=Product.objects.filter(category=cat)
        n=len(prod)
        nslides=n//4 + ceil((n/4)-(n//4))
        allprods.append([prod,range(1,nslides),nslides])

    params={'allprods':allprods}
    return render(request,'shop/index.html',params)
def about(request):
    return render(request,'shop/about.html')
def contact(request):
    if request.method=="POST":
        name=request.POST.get('name','')
        email=request.POST.get('email','')
        phone=request.POST.get('phone','')
        subject=request.POST.get('subject','')
        message=request.POST.get('message','')
        contact=Contact(name=name,email=email,phone=phone,subject=subject,message=message)
        contact.save()
    return render(request,'shop/contact.html')
def tracker(request):
    if request.method=="POST":
        orderId = request.POST.get('orderId', '')
        email = request.POST.get('email', '')
        
        if not orderId or not email:
            return JsonResponse({'error': 'Order ID and email are required'}, status=400)
            
        try:
            order = Order.objects.filter(id=orderId, email=email)
            if len(order) > 0:
                updates = OrderUpdate.objects.filter(order_id=orderId)
                updates_list = []
                for item in updates:
                    updates_list.append({
                        'text': item.update_desc,
                        'time': item.timestamp.strftime('%Y-%m-%d')
                    })
                return JsonResponse(updates_list, safe=False)
            else:
                return JsonResponse([], safe=False)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return render(request, 'shop/tracker.html')

def search(request):
   query = request.GET.get('query', '')
   if not query:
        products = []
   else:
        products = Product.objects.filter(
            Q(product_name__icontains=query) |
            Q(desc__icontains=query) |
            Q(category__icontains=query)
        )
    
   params = {
        'products': products,
        'query': query
    }
   return render(request, 'shop/search.html', params)
    
def productview(request,myid):
    product=Product.objects.filter(id=myid)
    print(product)
    return render(request,'shop/prodview.html',{"product":product[0]})
def checkout(request):
    thank = False
    id = None  
    if request.method=="POST":
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        address = request.POST.get('address', '')
        zip_code = request.POST.get('zip', '')
        phone = request.POST.get('phone', '')
        state = request.POST.get('state', '')
        payment_method = request.POST.get('payment', '')
        order = Order(name=name, email=email, address=address, zip_code=zip_code, phone=phone, state=state, payment_method=payment_method)
        order.save()
        update = OrderUpdate(order_id=order.id, update_desc="The order has been placed")
        update.save()
        thank=True
        id=order.id
    return render(request,'shop/checkout.html', {'thank':thank, 'id': id})
    
