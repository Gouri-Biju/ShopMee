import calendar
from datetime import datetime, timezone
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.core.files.storage import FileSystemStorage
from shopme.models import Category, Chat, Complaint, Damaged, DeliveryBoys, Login, Order_details, Order_master, Product_request, Products, Rating, Seller, Set_to_Deliver, Stocks, Store, User

# Create your views here.
def index(request):
    p=Products.objects.all()
    return render(request, 'index1.html',{'p':p})

def login(request):
    if 'submit' in request.POST:
        uname = request.POST['uname']
        pwd = request.POST['pwd']

        try:
            o = Login.objects.get(uname=uname, pwd=pwd)
            request.session['login_id'] = o.id

            if o.user_type == 'admin':
                return HttpResponse("<script>alert('Logged in as Admin');window.location='/adminhome'</script>")
            elif o.user_type == 'deliveryboy':
                db = DeliveryBoys.objects.get(login_id_id=o.id)
                request.session['deliveryboy_id'] = db.id
                return HttpResponse("<script>alert('Logged in as Delivery Boy');window.location='/deliveryboyhome'</script>")
            elif o.user_type == 'seller':
                s = Seller.objects.get(login_id_id=o.id)
                if s.status == 'pending':
                    return HttpResponse("<script>alert('Your shop is under review');window.location='/login'</script>")
                else:
                    request.session['seller_id'] = s.id
                    return HttpResponse("<script>alert('Logged in as Seller');window.location='/sellerhome'</script>")
            elif o.user_type == 'user':
                u = User.objects.get(login_id_id=o.id)
                request.session['user_id'] = u.id
                return HttpResponse("<script>alert('Logged in as User');window.location='/userhome'</script>")
            elif o.user_type == 'store':
                st = Store.objects.get(login_id_id=o.id)
                request.session['store_id'] = st.id
                return HttpResponse("<script>alert('Logged in as Store');window.location='/storehome'</script>")
            else:
                return HttpResponse("<script>alert('Invalid User Type');window.location='/login'</script>")
        
        except Login.DoesNotExist:
            return HttpResponse("<script>alert('Invalid username or password');window.location='/login'</script>")
        
        except Exception as e:
            # Optional: log exception or display a generic error
            return HttpResponse(f"<script>alert('An error occurred: {str(e)}');window.location='/login'</script>")

    return render(request, 'login.html')

def adminhome(request):
    return render(request,'admin.html')

def deliveryboyhome(request):
    return render(request,'deliveryboyhome.html')


def sellerhome(request):
    return render(request,'sellerhome.html')

def userhome(request):
    return render(request,'user/userhome.html')

def storehome(request):
    return render(request,'store/storehome.html')

def register(request):
    return render(request,'register.html')

def products(request):
    p=Products.objects.all()
    return render(request, 'products.html', {'p':p})

def shop(request):
    s=Seller.objects.all()
    return render(request,'shop.html',{'s':s})

def shopaccept(request,id):
    s=Seller.objects.get(id=id)
    s.status='Shop Accepted'
    s.save()
    return HttpResponse("<script>alert('Seller ACCEPTED!');window.location='/shop'</script>")

def shopdecline(request,id):
    s=Seller.objects.get(id=id)
    s.status='Shop Declined'
    s.save()
    return HttpResponse("<script>alert('Shop DECLINED!');window.location='/shop'</script>")

def customer(request):
    c=User.objects.all()
    return render(request,'customer.html',{'c':c})

def category(request):
    c=Category.objects.all()
    if 'submit' in request.POST:
        cname=request.POST['cname']
        c=Category(category_name=cname)
        c.save()
        return HttpResponse("<script>alert('Category added successfully!');window.location='/category'</script>")
    return render(request,'category.html',{'c':c})

def editcategory(request,id):
    ce=Category.objects.get(id=id)
    c=Category.objects.all()
    if 'submit' in request.POST:
        ce.category_name=request.POST['cname']
        ce.save()
        return HttpResponse("<script>alert('Category updated successfully'); window.location='/category'</script>")
    return render(request,'category.html',{'c':c,'ce':ce})

def removecategory(request,id):
    c=Category.objects.get(id=id)
    c.delete()
    return HttpResponse("<script>alert('Category removed successfully'); window.location='/category'</script>")

def stocks(request):
    s=Stocks.objects.all()
    return render(request,'stocks.html',{'s':s})

def deliveryboys(request):
    d=DeliveryBoys.objects.all()
    if 'submit' in request.POST:
        fname=request.POST['fname']
        lname=request.POST['lname']
        hname=request.POST['hname']
        phone=request.POST['phone']
        pincode=request.POST['pincode']
        place=request.POST['place']
        email=request.POST['email']
        username=request.POST['uname']
        passwordi=request.POST['pwd']
        l=Login(uname=username,pwd=passwordi,user_type='deliveryboy')
        l.save()
        b=DeliveryBoys(fname=fname,lname=lname,hname=hname,phone=phone,pincode=pincode,place=place,email=email,login_id_id=l.pk)
        b.save()
        return HttpResponse("<script>alert('Delivery boy added successfully!'); window.location='/deliveryboys'</script>")
    return render(request,'deliveryboys.html',{'d':d})

def editdeliveryboy(request,id):
    b=DeliveryBoys.objects.get(id=id)
    if 'submit' in request.POST:
        b.fname=request.POST['fname']
        b.lname=request.POST['lname']
        b.hname=request.POST['hname']
        b.phone=request.POST['phone']
        b.pincode=request.POST['pincode']
        b.place=request.POST['place']
        b.email=request.POST['email']
        b.save()
        return HttpResponse("<script>alert('Delivery Boy details updated successfully'); window.location='/deliveryboys'</script>")
    return render(request,'deliveryboys.html',{'b':b,'ed':b})

def removedeliveryboy(request,id):
    b=DeliveryBoys.objects.get(id=id)
    # l_id=b.login_id_id
    l=Login.objects.get(id=b.login_id_id)
    b.delete()
    l.delete()
    return HttpResponse("<script>alert('Delivery boy removed'); window.location='/deliveryboys'</script>")

def complaint(request):
    c=Complaint.objects.all()
    if 'submit' in request.POST:
        id=request.POST['id']
        reply=request.POST['reply']
        c=Complaint.objects.get(id=id)
        c.reply=reply
        c.save()
        return HttpResponse("<script>alert('Reply send successfully'); window.location='/complaints'</script>")
    return render(request,'complaint.html',{'c':c})

#MODULE2

def sellerregister(request):
    if 'submit' in request.POST:
        sname=request.POST['sname']
        place=request.POST['place']
        landmark=request.POST['landmark']
        phone=request.POST['phone']
        email=request.POST['email']
        uname=request.POST['uname']
        pwd=request.POST['pwd']
        l=Login(uname=uname,pwd=pwd,user_type='seller')
        l.save()
        s=Seller(shop_name=sname,place=place,landmark=landmark,phone=phone,email=email,status='pending', login_id_id=l.pk)
        s.save()
        return HttpResponse("<script>alert('Registered as Seller successfully'); window.location='/login'</script>")

    return render(request, 'sellerregister.html')

def spcategory(request):
    sellerid=request.session['seller_id']
    c=Category.objects.all()
    p=Products.objects.filter(seller_id_id=sellerid)
    if 'submit' in request.POST:
        pname=request.POST['pname']
        details=request.POST['details']
        price=request.POST['price']
        image=request.FILES['image']
        fs=FileSystemStorage()
        saved_image_path=fs.save(image.name,image)
        categoryid=request.POST['categoryid']
        sellerid=request.session['seller_id']
        o=Products(pname=pname, details=details,price=price,image=saved_image_path,category_id_id=categoryid, seller_id_id=sellerid)
        o.save()
        return HttpResponse("<script>alert('Product added successfully!');window.location='/viewcategory'</script>")
    return render(request, 'seller/viewcategory.html',{'c':c,'p':p})

def productedit(request,pid):
    p=Products.objects.all()
    c=Category.objects.all()
    up=Products.objects.get(id=pid)
    if 'submit' in request.POST:
        up.pname=request.POST['pname']
        up.details=request.POST['details']
        up.price=request.POST['price']
        up.category_id_id=request.POST['categoryid']
        up.save()
        return HttpResponse("<script>alert('Product edited sucessfully');window.location='/viewcategory'</script>")
    return render(request, 'seller/viewcategory.html',{'up':up,'p':p,'c':c})

def productdelete(request,pid):
    pd=Products.objects.get(id=pid)
    pd.delete()
    return HttpResponse("<script>alert('Product deleted successfully!');window.location='/viewcategory'</script>")
  # return HttpResponse("<script>alert('Product deleted successfully!');window.location='/viewcategory'<script>")

def sellerstock(request):
    seid=request.session['seller_id']
    p=Products.objects.filter(seller_id_id=seid)
    fils=Stocks.objects.filter(product_id__seller_id_id=seid)
    s=Stocks.objects.all()
    p=Products.objects.all()
    if 'submit' in request.POST:
        product_id_id=request.POST['productid']
        quantity=request.POST['stocks']
        date_time=datetime.now()
        s=Stocks(product_id_id=product_id_id,quantity=quantity,date_time=date_time)
        s.save()
        return HttpResponse("<script>alert('stock added successfully'); window.location='/viewstocks'</script>")
    return render(request,'seller/viewstocks.html',{'s':fils,'p':p})

def sellerstockadd(request,id):
    s=Stocks.objects.all()
    sg=Stocks.objects.filter(product_id_id=id)
    p=Products.objects.all()
    ps=Products.objects.get(id=id) 
    if 'submit' in request.POST:
        product_id_id=request.POST['productid']
        quantity=request.POST['stocks']
        date_time=datetime.now()
        s=Stocks(product_id_id=product_id_id,quantity=quantity,date_time=date_time)
        s.save()
        return HttpResponse("<script>alert('stock added successfully'); window.location='/viewstocks'</script>")
    return render(request,'seller/viewstocksfromproducts.html',{'s':s,'p':p,'ps':ps})


def stockedit(request,sid):
    se=Stocks.objects.get(id=sid)
    s=Stocks.objects.all()
    p=Products.objects.all()
    if 'submit' in request.POST:
        se.quantity=request.POST['stocks']
        se.save()
        print(se.quantity)
        # se.save()
        return HttpResponse("<script>alert('stock editted successfully'); window.location='/viewstocks'</script>")
    return render(request, 'seller/viewstocks.html',{'s':s,'p':p,'se':se})

def stockdelete(request,sid):
    se=Stocks.objects.get(id=sid)
    se.delete()
    return HttpResponse("<script>alert('stock deleted successfully'); window.location='/viewstocks'</script>")
    
def vieworders(request):
    od=Order_details.objects.all()
    db=DeliveryBoys.objects.all()
    order=od.select_related('ordermaster_id')
    so = order.filter(ordermaster_id__seller_id=request.session['seller_id'])
    if 'submit' in request.POST:
        adb=request.POST['adb'] 
        oi= request.POST['omid']
        sd=Set_to_Deliver(deliveryboy_id_id=adb, ordermaster_id_id=oi, status='Assigned deliveryboy')
        sd.save()
        return HttpResponse("<script>alert('Order Accepted and assigned'); window.location='/viewstocks'</script>")

    return render(request, 'seller/orderdetails.html',{'od':so,'db':db})

def acceptorder(request,oid):
    aom=Order_master.objects.get(id=oid)
    aom.status='Order accepted by the Seller'
    aom.save()
    return HttpResponse(f"""
        <script>
            alert('Order Accepted');
            window.location='/assigndelivery/{oid}';
        </script>
    """)

def assigndelivery(request,oid):    
    db=DeliveryBoys.objects.all()
    if 'submit' in request.POST:
        dbid=request.POST['dbid'] 
        sd=Set_to_Deliver(deliveryboy_id_id=dbid, ordermaster_id_id=oid, status='Assigned deliveryboy')
        sd.save()
        aom=Order_master.objects.get(id=oid)
        aom.status='Delivery Assigned'
        aom.save()
        return HttpResponse("<script>alert('Order Assigned'); window.location='/vieworders'</script>")
    return render(request, 'seller/assigndeliveryboy.html',{'db':db})

def rejectorder(request,oid):
    ao=Order_master.objects.get(id=oid)
    ao.status='Order rejected by the Seller'
    ao.save()
    return HttpResponse("<script>alert('Order rejected'); window.location='/vieworders'</script>")
    

def viewpayements(request):
    o=Order_details.objects.all()
    return render(request, 'seller/viewpayements.html',{'o':o})

def updatepayment(request,pid):
    p=Order_details.objects.get(id=pid)
    om=Order_master.objects.get(id=p.ordermaster_id_id)
    om.status='Payment done'
    om.save()
    return HttpResponse("<script>alert('Payment Status Updated!');window.location='/viewpayements'</script>")


def ratings(request):
    r=Rating.objects.all()
    return render(request,'seller/ratings.html',{'r':r})

# def suggestionsbasedonhistory(request):
#     uid=request.session['user_id']
#     user_orders = Order_master.objects.filter(user_id_id=uid)
#     order_ids = user_orders.values_list('id', flat=True)
#     od = Order_details.objects.filter(ordermaster_id_id__in=order_ids)
#     product_ids = od.values_list('product_id_id', flat=True)
#     suggested_products = Products.objects.filter(id__in=product_ids).distinct()
#     return render(request, 'user/suggested.html', {'sp': suggested_products})    
    
def suggestionsbasedonhistory(request):
    od=Order_details.objects.all()
    product_ids = od.values_list('product_id_id', flat=True)
    suggested_products = Products.objects.filter(id__in=product_ids).distinct()
    return render(request, 'user/suggested.html', {'sp': suggested_products})

def orderhistory(request):
    uid=request.session['user_id']
    user_orders = Order_master.objects.filter(user_id_id=uid)
    order_ids = user_orders.values_list('id', flat=True)
    od = Order_details.objects.filter(ordermaster_id_id__in=order_ids)
    return render(request, 'user/userviewordershistory.html',{'od':od})
    
def addstore(request):
    s=Store.objects.all()    
    if 'submit' in request.POST:
        name=request.POST['name']
        place=request.POST['place']
        phone=request.POST['phone']
        email=request.POST['email']
        login_id_id=request.session['login_id']
        seller_id_id=request.session['seller_id']
        uname=request.POST['uname']
        pwd=request.POST['pwd']
        l=Login(uname=uname,pwd=pwd, user_type='store')
        l.save()
        ns=Store(name=name,place=place,phone=phone,email=email, login_id_id=l.pk,seller_id_id=seller_id_id)
        ns.save()
        return HttpResponse("<script>alert('Store added successfully'); window.location='/addstore'</script>")
    return render(request,'seller/store.html',{'s':s})

def storeedit(request,sid):
    s=Store.objects.get(id=sid)
    if 'submit' in request.POST:
        s.name=request.POST['name']
        s.place=request.POST['place']
        s.phone=request.POST['phone']
        s.email=request.POST['email']
        s.save()
        return HttpResponse("<script>alert('Store details updated successfully'); window.location='/addstore'</script>")
    return render(request,'seller/store.html',{'ps':s})

def storedelete(request,sid):
    s=Store.objects.get(id=sid)
    l=Login.objects.get(id=s.login_id_id)
    s.delete()
    l.delete()
    return HttpResponse("<script>alert('Store deleted successfully'); window.location='/addstore'</script>")


def damagedproducts(request):
    d=Damaged.objects.all()
    if 'submit' in request.POST:
        pid= request.POST['pid']
        dreply = request.POST['dreply']
        d = Damaged.objects.get(id=pid)
        d.status = dreply
        d.save()
        return HttpResponse("<script>alert('Reply sent successfully'); window.location='/damagedproducts'</script>")
    return render(request,'seller/damagedproducts.html',{'d':d})

def productrequest(request):
    pr=Product_request.objects.all()
    return render(request, 'seller/productrequest.html',{'pr':pr})

from django.db.models import Q
def chat(request,pid):
    storeid=pid
    seid= request.session['seller_id']
    lid= request.session['login_id']
    print("Login ID:", lid)
    
    s=Seller.objects.get(id=seid)
    sellerid=s.login_id_id
    c = Chat.objects.filter(
        Q(sender_id=sellerid, reciever_id=storeid) |
        Q(sender_id=storeid, reciever_id=sellerid)
    )
    print(sellerid, storeid)
    if 'submit' in request.POST:
        chat_msg = request.POST.get("chat")
        nc= Chat(chat=chat_msg, sender_id=sellerid, reciever_id=storeid, date_time=datetime.now(), sender_type='seller', reciever_type='store')
        nc.save()
    return render(request, 'chattostore.html', {'c': c})

# def chat(request, pid):
#     storeid = pid  # ID of the store (sender of message)
#     seid = request.session.get('seller_id')  # Current logged-in seller's ID

#     if not seid:
#         # Handle unauthorized access
#         return redirect('login')  # Or any other page

#     seller = Seller.objects.get(id=seid)
#     seller_login_id = seller.login_id_id  # Assumes relation to Login model

#     if request.method == "POST":
#         chat_msg = request.POST.get("chat")
#         if chat_msg:
#             Chat.objects.create(
#                 sender_id=seller_login_id,
#                 reciever_id=storeid,
#                 chat=chat_msg
#             )
#             return redirect('chattostore', pid=storeid)

#     # cr: messages from store to seller
#     cr = Chat.objects.filter(reciever_id=seller_login_id, sender_id=storeid)
    
#     # cl: messages from seller to store
#     cl = Chat.objects.filter(sender_id=seller_login_id, reciever_id=storeid)

#     return render(request, 'chat.html', {'cl': cl, 'cr': cr})

def chatold(request,pid):
    s = Store.objects.all()
    sid = request.session.get('seller_id')
    request.session['lid'] = sid  # so it can be accessed in template as session['lid']

    # Fetch all chats where this seller is sender or receiver
    chats = Chat.objects.filter(sender_id=sid) | Chat.objects.filter(reciever_id=sid)
    chats = chats.order_by('date_time')  # Optional: sort by time

    # Prepare data for template
    chat_data = []
    for chat in chats:
        chat_data.append({
            'sender_id': chat.sender_id,
            'message': chat.chat
        })

    # Handle new message
    if 'submit' in request.POST:
        sender_id = sid
        reciever_id = pid  # You must include a hidden or dropdown field for 'rec' in your form
        message = request.POST['msg']
        date_time = datetime.now()

        new_chat = Chat(
            sender_id=sender_id,
            reciever_id=reciever_id,
            chat=message,
            date_time=date_time
        )
        new_chat.save()

        return HttpResponse("<script>alert('Message sent'); window.location='/addstore'</script>")

    return render(request, 'newchat.html', {
        's': s,
        'data': {'msg': chat_data}
    })

#MODULE3-DELIVERYBOY

def assignedorders(request):
    dbid=request.session['deliveryboy_id']
    sd=Set_to_Deliver.objects.filter(deliveryboy_id_id=dbid, status='Assigned deliveryboy')
    return render(request, 'deliveryboy/dbassignedorders.html',{'sd':sd})

def dbpickup(request,dpid):
    sd=Set_to_Deliver.objects.get(id=dpid)
    sd.status='Out for Delivery'
    sd.save()
    om=Order_master.objects.get(id=sd.ordermaster_id_id)
    om.status='Out for Delivery'
    om.save()
    return HttpResponse("<script>alert('Order Picked up - Status Updated!');window.location='/assignedorders'</script>")

def dbpickeduporders(request):
    dpid=request.session['deliveryboy_id']
    sd=Set_to_Deliver.objects.filter(deliveryboy_id_id=dpid, status='Out for Delivery')
    return render(request, 'deliveryboy/dbpickeduporders.html',{'sd':sd})

def dbdelivered(request,did):
    sd=Set_to_Deliver.objects.get(id=did)
    sd.status='Delivered'
    sd.save()
    om=Order_master.objects.get(id=sd.ordermaster_id_id)
    om.status='Delivered'
    om.save()
    return HttpResponse("<script>alert('Status Updated!');window.location='/pickeduporders'</script>")

#MODULE 3 - USER
def userregister(request):
    if 'submit' in request.POST:
        fname=request.POST['fname']
        lname=request.POST['lname']
        hname=request.POST['hname']
        place=request.POST['place']
        pincode=request.POST['pincode']
        phone=request.POST['phone']
        email=request.POST['email']
        uname=request.POST['uname']
        pwd=request.POST['pwd']
        l=Login(uname=uname,pwd=pwd,user_type='user')
        l.save()
        s=User(fname=fname,lname=lname,hname=hname,place=place,pincode=pincode,phone=phone,email=email, login_id_id=l.pk)
        s.save()
        return HttpResponse("<script>alert('Registered as User successfully'); window.location='/login'</script>")
    return render(request,'user/userregister.html')

def usershops(request):
    s=Store.objects.all()
    p=Products.objects.all()
    r=Rating.objects.all()
    c=Category.objects.all()
    if 'submit' in request.POST:
        cid=request.POST['cat']
        fp=p.filter(category_id_id=cid)
        print('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa')
        return render(request,'user/usershop.html',{'s':s,'p':p,'c':c,'r':r,'fp':fp})
    if 'order' in request.POST:
        seid=request.POST['seid']
        q=request.POST['quantity']
        sep=Products.objects.get(id=seid)
        pr=sep.price
        total=int(pr)*int(q)
        seller_id_id=sep.seller_id_id
        user_id_id=request.session['user_id']
        date_time=datetime.now()
        status='Ordered'
        m=request.POST['mode']
        om=Order_master(date_time=date_time, status=status,seller_id_id=seller_id_id,user_id_id=user_id_id, total=total)
        om.save()
        o=om.pk
        od=Order_details(amount=total,ordermaster_id_id=o,product_id_id=seid,quantity=q)
        od.save()
        if m=='online':
            return HttpResponse("<script>alert('redirecting to GooglePay');window.location='/usershops'</script>")
        else:
            return HttpResponse("<script>alert(' Order success!');window.location='/usershops'</script>")

    return render(request,'user/usershop.html',{'s':s,'p':p,'c':c,'r':r})

def shopeproducts(request,id):
    s=Store.objects.get(id=id)
    p=Products.objects.filter(seller_id_id=s.seller_id_id)
    c=Category.objects.all()
    if 'submit' in request.POST:
        cid=request.POST['cat']
        fp=p.filter(category_id_id=cid)
        return render(request,'user/usersshopeproductshop.html',{'s':s,'p':p,'c':c,'fp':fp})
    return render(request, 'user/shopeproducts.html', {'s': s, 'p': p, 'c': c})

def addtocart(request,pid,price):
    pro_details = Products.objects.get(id=pid)
    
    if 'add_cart' in request.POST:
        qty = int(request.POST['qty']) 
        total = float(request.POST['total'])  

        try:
            res = Order_master.objects.get(user_id=request.session['user_id'], status='pending')
            res.total = float(res.total) + total
            res.save()

        except Order_master.DoesNotExist:
            current_datetime = datetime.now()
            res = Order_master(total=total, date_time=  datetime.now(), status='pending', user_id_id=request.session['user_id'], seller_id_id=pro_details.seller_id_id)
            res.save()
        try:
            res1 = Order_details.objects.get(ordermaster_id_id=res.pk,product_id_id=pid)
            res1.quantity = float(res1.quantity) + qty
            res1.amount=float(res1.amount)+total
            res1.save()

        except Order_details.DoesNotExist:
            order_detail1 = Order_details(ordermaster_id_id=res.pk,product_id_id=pid,quantity=qty,amount=price)
            order_detail1.save()
        return HttpResponse("<script>alert('Product Added To Cart Successfully!');window.location='/usershops'</script>")
    return render(request, 'user/addtocart.html', {'pro_details': pro_details})

def uservieworders(request):
    uid=request.session['user_id']
    user_orders = Order_master.objects.get(user_id_id=uid, status='pending')
    omid = user_orders.id
    od = Order_details.objects.filter(ordermaster_id=omid)
    return render(request, 'user/uservieworders.html',{'od':od,'omid':omid})

# def uservieworders(request):
#     uid=request.session['user_id']
#     user_orders = Order_master.objects.filter(user_id_id=uid, status='pending')
#     order_ids = user_orders.values_list('id', flat=True)
#     od = Order_details.objects.filter(ordermaster_id_id__in=order_ids)
#     return render(request, 'user/uservieworders.html',{'od':od})

def usercomplaint(request):
    uid=request.session['user_id']
    c=Complaint.objects.filter(user_id_id=uid)
    if 'submit' in request.POST:
        complaint=request.POST['complaint']
        date_time=datetime.now()
        nc=Complaint(user_id_id=uid, complaint=complaint, date_time=date_time)
        nc.save()
    return render(request,'user/usercomplaint.html',{'c':c})

# def userpayment(request,omid):
#     if 'payment' in request.POST:
#         om=Order_master.objects.get(id=omid)
#         om.status='Payment done'
#         om.save()
#         od=Order_details.objects.filter(ordermaster_id_id   =omid)
#         for o in od:
#             product_id = o.product_id_id
#             quantity = o.quantity
#             stock = Stocks.objects.get(product_id_id=product_id)
#             sq=stock.quantity
#             a= sq - quantity
#             stocks.quantity = a
#             stocks.save()                
#         return HttpResponse("<script>alert('Payment Success!');window.location='/userhome'</script>")

#     # if 'payment' in request.POST:
#     return render(request,'user/userpayment.html')

# def userpayment(request, omid):
#     if 'payment' in request.POST:
#         # Update order status
#         om = Order_master.objects.get(id=omid)
#         om.status = 'Payment done'
#         om.save()

#         # Fetch all ordered items
#         od = Order_details.objects.filter(ordermaster_id_id=omid)
#         for o in od:
#             product_id = o.product_id
#             quantity = o.quantity

#             # Fetch stock for the product
#             stock = Stocks.objects.get(product_id=product_id)

#             # Subtract quantity from stock
#             stock.quantity = int(stock.quantity) - int(quantity)
#             stock.save()


#         return HttpResponse("<script>alert('Payment Success!');window.location='/userhome'</script>")

#     return render(request, 'user/userpayment.html')

def userpayment(request, omid):
    if 'payment' in request.POST:
        om = Order_master.objects.get(id=omid)
        od = Order_details.objects.filter(ordermaster_id_id=omid)

        # Check stock availability for all items before proceeding
        for o in od:
            product_id = o.product_id_id
            quantity = int(o.quantity)

            try:
                stock = Stocks.objects.get(product_id_id=product_id)
                current_stock = int(stock.quantity)
                if current_stock < quantity:
                    return HttpResponse(f"<script>alert('Not enough stock for the product. Available: {current_stock}, Required: {quantity}');window.history.back();</script>")
            except Stocks.DoesNotExist:
                return HttpResponse(f"<script>alert('Stock record not found for the product.');window.history.back();</script>")

        # All stock is sufficient — proceed with payment and stock deduction
        om.status = 'Payment done'
        om.save()

        for o in od:
            product_id = o.product_id_id
            quantity = int(o.quantity)
            stock = Stocks.objects.get(product_id_id=product_id)
            stock.quantity = int(stock.quantity) - quantity
            stock.save()

        return HttpResponse("<script>alert('Payment Success!');window.location='/userhome'</script>")

    return render(request, 'user/userpayment.html')


#MODULE 4 STORE

def storeprofile(request):
    sp=Store.objects.get(id=request.session['store_id'])
    return render(request,'store/storeprofile.html',{'sp':sp})

def storeproducts(request):
    stid=request.session['store_id']
    sto=Store.objects.get(id=stid)
    s=sto.seller_id_id
    p=Products.objects.filter(seller_id_id=s)
    return render(request, 'store/storeproducts.html',{'p':p})

def storereportdamage(request):
    d=Damaged.objects.all()
    p=Products.objects.all()
    if 'submit' in request.POST:
        product_id_id=request.POST['pid']
        date_time=datetime.now()
        status='Waiting for the sellers response'
        store_id_id=request.session['store_id']
        ds=Damaged(product_id_id=product_id_id, date_time=date_time, store_id_id=store_id_id,status=status)
        ds.save()
        return HttpResponse("<script>alert('Damage reported successfully!');window.location='/storereportdamage'</script>")
    return render(request, 'store/storereportdamage.html',{'d':d,'p':p})

def storeproductrequest(request):
    ls=Stocks.objects.filter(quantity__lt=4)
    if 'submit' in request.POST:
        product_id_id=request.POST['pid']
        seller_id_id=request.POST['sid']
        date_time=datetime.now()
        spr=Product_request(product_id_id=product_id_id, seller_id_id=seller_id_id, date_time=date_time)
        spr.save()
        return HttpResponse("<script>alert('Product request send successfully!');window.location='/storeproductrequest'</script>")
    return render(request,'store/storeproductrequest.html',{'ls':ls})
    
def chattoseller(request):
    stid=request.session['login_id']
    store=Store.objects.get(login_id_id=stid)
    rol=store.seller_id_id
    seo=Seller.objects.get(id=rol)
    rl=seo.login_id_id  # reciever id
    print(rl,stid)
    c=Chat.objects.filter(
        Q(sender_id=stid, reciever_id=rl) |
        Q(sender_id=rl, reciever_id=stid)
    )
    # cl=Chat.objects.filter(reciever_id=stid)
    # cr=Chat.objects.filter(sender_id=stid)
    if 'submit' in request.POST:
        chat=request.POST['chat']
        date_time=datetime.now()
        nc=Chat(sender_id=stid,chat=chat, reciever_id=rl,date_time=date_time, sender_type='store', reciever_type='seller')
        nc.save()
        return HttpResponse("<script>alert('Message send'); window.location='/chattoseller'</script>")
    
    return render(request,'chat.html',{'c':c})

from django.utils.timezone import make_aware

def storereport(request):
    o = []
    months = [
        ('1', 'January'), ('2', 'February'), ('3', 'March'), ('4', 'April'),
        ('5', 'May'), ('6', 'June'), ('7', 'July'), ('8', 'August'),
        ('9', 'September'), ('10', 'October'), ('11', 'November'), ('12', 'December')
    ]
    years = list(range(2020, datetime.now().year + 1))  # Dynamically up to current year

    if 'submit' in request.POST:
        month = int(request.POST.get('month'))
        year = int(request.POST.get('year'))
        try:
            first_day = datetime(year, month, 1)
            last_day = datetime(year, month, calendar.monthrange(year, month)[1], 23, 59, 59)
            first_day = make_aware(first_day)
            last_day = make_aware(last_day)
            o = Order_details.objects.select_related('ordermaster_id').filter(ordermaster_id_id__date_time__range=(first_day, last_day))
            # od=Order_details.objects.filter(ordermaster_id=orders)
        except ValueError:
            o = []

    return render(request, 'store/storereport.html', {'o': o, 'months': months, 'years': years})

    # return render(request, 'store/storereport.html')
