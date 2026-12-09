
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
import io, json, re
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from icode49 import models
from django.template.loader import get_template

from django.conf import settings
from django.core.mail import send_mail
from django.core.mail import EmailMessage, get_connection

from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse, FileResponse
from django.core.mail import EmailMessage
import requests
from .serializer import AdminRightSerializer, AdminUserSerializer, BlogCategorySerializer, BlogDetailSerializer, PortfolioCategorySerializer, \
    TechnologySerializer, PortfolioDetailSerializer, PortfolioListSerializer, BlogDetailSlugSerializer, TestimonialDetailSerializer, \
    ServiceSerializer, ContactUsSerializer, HiringDepartmentSerializer, HiringDetailSerializer, JobHiringDetailSerializer, BlogListSerializer, \
    BlogDataSerializer, FAQDetailSerializer, PageLinkOGDataSerializer, UAEBlogListSerializer, UaePortfolioDetailSerializer, \
    UaeTestimonialDetailSerializer, UAEContactUsSerializer, UaePageLinkOGDataSerializer, CaseStudyCreateSerializer, CaseStudyListSerializer, CaseStudyDropdownSerializer

from django.db import transaction
from django.db.models import Q, Value
from django.core.mail.backends.smtp import EmailBackend
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError
from icode49.custom_pagination.pagination import CustomPagination
from django.db.models.functions import Coalesce, Concat



CONTACT_GODADDY_EMAIL = 'hello@icode49.com'
HR_GODADDY_EMAIL = 'hr@icode49.com'



@csrf_exempt
def send_contact_mail(subject, context, email):

    if CONTACT_GODADDY_EMAIL == email:
        htmlgen = get_template("contact_to_us.html").render(context)
    else:
        htmlgen = get_template("contact_us_user.html").render(context)

    conf = settings.EMAIL_CONFIGS['support']

    connection = EmailBackend(
        host=conf['EMAIL_HOST'],
        port=conf['EMAIL_PORT'],
        username=conf['EMAIL_HOST_USER'],
        password=conf['EMAIL_HOST_PASSWORD'],
        use_tls=conf['EMAIL_USE_TLS'],
        use_ssl=conf['EMAIL_USE_SSL'],
        fail_silently=False,
    )
    # print(connection, 'connection')
    send_mail(
        subject=subject,
        message=htmlgen,
        from_email=conf['EMAIL_HOST_USER'],
        recipient_list=[email],
        connection=connection,
        fail_silently=False,
        html_message=htmlgen
    )


    # connection = get_connection(
    #     backend=settings.EMAIL_BACKEND,
    #     host=settings.EMAIL_HOST,
    #     port=settings.EMAIL_PORT,
    #     username=settings.HELLO_EMAIL_HOST_USER,
    #     password=settings.HELLO_EMAIL_HOST_PASSWORD,
    #     use_tls=settings.EMAIL_USE_TLS
    # )

    # email = EmailMessage(
    #     subject=subject,
    #     body=htmlgen,
    #     from_email=settings.HELLO_EMAIL_HOST_USER,
    #     to=to_emails,
    #     connection=connection
    # )
    # email.content_subtype = "html"  # Mark the body as HTML
    # email.send()

    return





@csrf_exempt
def send_hr_mail(subject, context, email):
    if HR_GODADDY_EMAIL == email:
        htmlgen = get_template("career_to_icode49.html").render(context)
    else:
        htmlgen = get_template("career_to_user.html").render(context)

    conf = settings.EMAIL_CONFIGS['default']

    connection = EmailBackend(
        host=conf['EMAIL_HOST'],
        port=conf['EMAIL_PORT'],
        username=conf['EMAIL_HOST_USER'],
        password=conf['EMAIL_HOST_PASSWORD'],
        use_tls=conf['EMAIL_USE_TLS'],
        use_ssl=conf['EMAIL_USE_SSL'],
        fail_silently=False,
    )
    # print(connection, 'connection-----hr')
    send_mail(
        subject=subject,
        message=htmlgen,
        from_email=conf['EMAIL_HOST_USER'],
        recipient_list=[email],
        connection=connection,
        fail_silently=False,
        html_message=htmlgen
    )

    # print("hsfghbgb")

    # connection = get_connection(
    #     backend=settings.EMAIL_BACKEND,
    #     host=settings.EMAIL_HOST,
    #     port=settings.EMAIL_PORT,
    #     username=settings.HR_EMAIL_HOST_USER,
    #     password=settings.HR_EMAIL_HOST_PASSWORD,
    #     use_tls=settings.EMAIL_USE_TLS
    # )

    # email = EmailMessage(
    #     subject=subject,
    #     body=htmlgen,
    #     from_email=settings.HR_EMAIL_HOST_USER,
    #     to=to_emails,
    #     connection=connection
    # )
    # email.content_subtype = "html"  # Mark the body as HTML
    # email.send()

    return






# Create your views here.
def custom_404(request, exception=None):
    return render(request, "404_page.html", status=404)



@csrf_exempt
def contact_us_form(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    firstname = python_data.get('firstname')
    lastname = python_data.get('lastname')
    mobile_number = python_data.get('mobile_number')
    email = python_data.get('email')
    country_code = python_data.get('country_code')
    message = python_data.get('message')
    ip_address = python_data.get('ip_address')

    if ip_address != "122.167.187.175":
        contact_us = models.ContactUs.objects.create(
            firstname = firstname,
            lastname = lastname,
            mobile_number = mobile_number,
            email = email,
            country_code = country_code,
            message = message,
            ip_address=ip_address
        ).save()
        
        address = ''
        if ip_address != None:
            response = requests.get(f'https://ipinfo.io/{ip_address}/json')
            data = response.json()
            address = data.get('city') + ', ' + data.get('region') + ', ' + data.get('country')

        context = {'firstname': firstname}
        context_us = {'firstname':firstname,'lastname':lastname,'mobile_number':mobile_number,'email':email,'message': message, 'ip_address':ip_address, 'address':address}

        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Done',
            'context': context,
            'context_us':context_us,
            'email':email,
            'email_type':'contact'
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Done'
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def mail_send(request):    
    # print("request---method--->",request.method)
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    context = python_data.get('context')
    context_us = python_data.get('context_us')
    email = python_data.get('email')
    uae = python_data.get('uae')
    # to_emails = [email]

    # print("python_data--mail_send----->",python_data)

    email_type = python_data.get('email_type', None)

    if email_type == 'contact':
        subject = "Thank You For Contacting Us"
        company_subject = "New Contact Submission"

        if uae:
            icode_mail = "www.icode49.ae"
        else:
            icode_mail = "www.icode49.com"

        context.update({'icode_mail':icode_mail})
        context_us.update({'icode_mail':icode_mail})
        send_contact_mail(subject, context, email)
        send_contact_mail(company_subject, context_us, CONTACT_GODADDY_EMAIL)
        # htmlgen = get_template("contact_us_user.html").render(context)
        # send_mail('Thank You for Reaching Out!',"password",f'iCode49 <{GODADDY_EMAIL}>',[email], fail_silently=False, html_message=htmlgen)
        # htmlgen_us = get_template("contact_to_us.html").render(context_us)
        # send_mail('📥 New OTT Solution Inquiry Received',"password",f'Regal Streaming Solutions <{GODADDY_EMAIL}>',[GODADDY_EMAIL], fail_silently=False, html_message=htmlgen_us)
        
    if email_type == 'career':
        subject = "Your Application is Received"
        company_subject = "Career Form Submission"

        send_hr_mail(subject, context, email)
        # print("mail SEND Successfully")
        send_hr_mail(company_subject, context_us, HR_GODADDY_EMAIL)
        # htmlgen = get_template("career_user.html").render(context)    
        # send_mail('Thank You for Reaching Out!',"password",f'Regal Streaming Solutions <{GODADDY_EMAIL}>',[email], fail_silently=False, html_message=htmlgen)
        # htmlgen_us = get_template("career_us.html").render(context_us)
        # send_mail('📥 New OTT Solution Inquiry Received',"password",f'Regal Streaming Solutions <{GODADDY_EMAIL}>',[GODADDY_EMAIL], fail_silently=False, html_message=htmlgen_us)


    res = {
        'statuscode' : 200,
        "status":"true",
        'message':'Done',
        }
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')



def get_ip_details(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    ip_address = python_data.get('ip_address')

    url = f"https://ipapi.co/{ip_address}/json/"
    response = requests.get(f'https://ipapi.co/{ip_address}/json/').json()
   
    res = {
        'statuscode' : 200,
        "status":"true",
        'message':response,
        
        }
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_contact_us_data(request):
    if request.method == 'POST':
        request_data = json.loads(request.body) if request.body else {}
        page_number = int(request_data.get('page_number', 1))
        page_size = int(request_data.get('page_size', 10))
        search = str(request_data.get('search', '') or '').strip()

        get_all_contact = models.ContactUs.objects.all()

        if search:
            get_all_contact = get_all_contact.annotate(
                full_name=Concat(
                    Coalesce('firstname', Value('')),
                    Value(' '),
                    Coalesce('lastname', Value('')),
                )
            ).filter(
                Q(full_name__icontains=search) |
                Q(firstname__icontains=search) |
                Q(lastname__icontains=search) |
                Q(email__icontains=search) |
                Q(mobile_number__icontains=search) |
                Q(message__icontains=search)
            )

        pagination_list = CustomPagination(get_all_contact, page_number=page_number, page_size=page_size)

        page_items = pagination_list.get_paginated_data()
        data = ContactUsSerializer(page_items, many=True).data
        pagination = pagination_list.get_pagination_response()
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': data,
            'pagination': pagination,   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def blog_category_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})
        
        category = python_data.get('category')
        check_category = models.BlogCategory.objects.filter(category = category).count()
        if check_category == 0:
            check_category = models.BlogCategory.objects.create(
                category = category
            ).save()

            res = {
                'statuscode' : 200,
                "status":"true",
                'message':'Blog Category create Succesfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'Blog category create successfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_blog_category(request):
    if request.method == 'POST':
        get_all_category = models.BlogCategory.objects.all()
        serialiser = BlogCategorySerializer(get_all_category, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def blog_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})

        category = python_data.get('category')
        title = python_data.get('title')
        poster = python_data.get('poster', None)
        poster_alt = python_data.get('poster_alt', None)
        image = python_data.get('image', None)
        image_alt = python_data.get('image_alt', None)
        description = python_data.get('description', None)
        author = python_data.get('author', None)
        publish_date = python_data.get('publish_date', None)
        read_time = python_data.get('read_time', None)
        seo_title = python_data.get('seo_title', None)
        seo_description = python_data.get('seo_description', None)
        seo_keywords = python_data.get('seo_keywords', None)
        og_title = python_data.get('og_title', None)
        og_description = python_data.get('og_description', None)
        og_image = python_data.get('og_image', None)
        og_type = python_data.get('og_type', None)
        og_image_alt = python_data.get('og_image_alt', None)
        service = python_data.get('service', None)
        slug = python_data.get('slug', None)
        

        if service not in [None,"","null"]:
            try:
                service = [int(x) for x in service.split(',')]
            except Exception as e:

                service = json.loads(service)


        blog = models.BlogDetail.objects.create(
            category_id = category,
            title = title,
            poster = poster,
            poster_alt = poster_alt,
            image = image,
            image_alt = image_alt,
            description = description,
            author = author,
            publish_date = publish_date,
            read_time = read_time,
            seo_title = seo_title,
            seo_description = seo_description,
            seo_keywords = seo_keywords,
            og_title = og_title,
            og_description = og_description,
            og_image = og_image,
            og_type = og_type,
            og_image_alt = og_image_alt,
            slug = slug,
            status = 'Active'
        )
        blog.save()
        blog.service.set(service)

        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Blog Added Succesfully.'        
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def blog_update(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        id = python_data.get('id')
        service = python_data.get('service', None)

        if service not in [None,"","null"]:
            try:
                service = [int(x) for x in service.split(',')]
            except Exception as e:

                service = json.loads(service)
        
        # print(python_data, 'python_data')
        blog_update = models.BlogDetail.objects.get(id = id)
        blog_update.category_id = python_data.get('category', blog_update.category_id)
        blog_update.title = python_data.get('title', blog_update.title)
        if type(python_data.get('poster')) != str:
            blog_update.poster = python_data.get('poster', blog_update.poster)
        blog_update.poster_alt = python_data.get('poster_alt', blog_update.poster_alt)
        
        if type(python_data.get('image')) != str:
            blog_update.image = python_data.get('image', blog_update.image)
        blog_update.image_alt = python_data.get('image_alt', blog_update.image_alt)
        blog_update.description = python_data.get('description', blog_update.description)
        blog_update.author = python_data.get('author', blog_update.author)
        blog_update.publish_date = python_data.get('publish_date', blog_update.publish_date)
        blog_update.read_time = python_data.get('read_time', blog_update.read_time)
        blog_update.seo_title = python_data.get('seo_title', blog_update.seo_title)
        blog_update.seo_description = python_data.get('seo_description', blog_update.seo_description)
        blog_update.seo_keywords = python_data.get('seo_keywords', blog_update.seo_keywords)
        blog_update.og_title = python_data.get('og_title', blog_update.og_title)
        blog_update.og_description = python_data.get('og_description', blog_update.og_description)
        if type(python_data.get('og_image')) != str:
            blog_update.og_image = python_data.get('og_image', blog_update.og_image)
        
        blog_update.og_type = python_data.get('og_type', blog_update.og_type)
        blog_update.og_image_alt = python_data.get('og_image_alt', blog_update.og_image_alt)
        blog_update.status =  python_data.get('status', blog_update.status)
        blog_update.slug =  python_data.get('slug', blog_update.slug)
        
        blog_update.save()
        blog_update.service.set(service)


        
        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Blog Update Succesfully.'        
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def admin_login(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})
        
        email = python_data.get('email')
        password = python_data.get('password') 
        check_email = models.AdminUser.objects.filter(email = email).count()

        if check_email == 1:
            check_password = models.AdminUser.objects.filter(email = email, password = password).count()
            if check_password == 1:
                get_user = models.AdminUser.objects.get(email = email)
                user_serialiser = AdminUserSerializer(get_user).data

                get_rights = models.AdminRight.objects.filter(user = get_user.id).order_by('id')    
                serialiser = AdminRightSerializer(get_rights, many=True)
                user_serialiser.update({'user_rights':serialiser.data})
                res = {
                    'statuscode' : 200,
                    "status":"true",
                    'data':user_serialiser        
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'Enter Valid Password'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        res = {
                'statuscode' : 406,
                "status":"false",
                'message':'Enter Valid email'        
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_blog_list(request):
    if request.method == 'POST':
        request_data = json.loads(request.body) if request.body else {}
        page_number = int(request_data.get('page_number', 1))
        page_size = int(request_data.get('page_size', 10))
        search = str(request_data.get('search', '') or '').strip()
        status = str(request_data.get('status', '') or '').strip()

        get_all_blog = models.BlogDetail.objects.all()
        if status:
            if status not in ('Active', 'Inactive'):
                return HttpResponse(
                    JSONRenderer().render({
                        'statuscode': 400,
                        'status': 'false',
                        'message': "status must be 'Active' or 'Inactive'",
                    }),
                    content_type='application/json',
                    status=400,
                )
            get_all_blog = get_all_blog.filter(status__iexact=status)

        if search:
            get_all_blog = get_all_blog.filter(
                Q(title__icontains=search) |
                Q(author__icontains=search) |
                Q(slug__icontains=search) |
                Q(seo_title__icontains=search) |
                Q(seo_keywords__icontains=search)
            )
        pagination_list = CustomPagination(get_all_blog, page_number=page_number, page_size=page_size)

        page_items = pagination_list.get_paginated_data()
        data = BlogDetailSerializer(page_items, many=True).data
        pagination = pagination_list.get_pagination_response()

        res = {
            'statuscode' : 200,
            "status":"true",
            'data': data,
            'pagination':pagination   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def blog_detail_admin(request):
    if request.method == 'POST':
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        blog = python_data.get('blog')
        
        get_blog = models.BlogDetail.objects.get(id = blog)
        blog_data = BlogListSerializer(get_blog).data
        faq = models.FAQDetail.objects.filter(blog = blog)
        faq_data = FAQDetailSerializer(faq, many=True).data
        
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': blog_data,
            'faq_data':faq_data
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def blog_list_web(request, slug):
    if request.method == 'POST':
        check_slug = models.Service.objects.filter(slug = slug).count()
        if check_slug == 1:
            all_blog = models.BlogDetail.objects.filter(
                service__slug=slug,
                status='Active'
            ).order_by('-id')[:4]
            serialiser = BlogDetailSerializer(all_blog, many=True)
            res = {
                'statuscode' : 200,
                "status":"true",
                'data': serialiser.data   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message': "Enter Valid slug."
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def portfolio_category_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})
        
        category = python_data.get('category')
        check_category = models.PortfolioCategory.objects.filter(category = category).count()
        if check_category == 0:
            check_category = models.PortfolioCategory.objects.create(
                category = category
            ).save()

            res = {
                'statuscode' : 200,
                "status":"true",
                'message':'Blog Category create Succesfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'Blog category create successfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_portfolio_category(request):
    if request.method == 'POST':
        get_all_category = models.PortfolioCategory.objects.all()
        serialiser = PortfolioCategorySerializer(get_all_category, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def technology_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})
        
        title = python_data.get('title')
        image = python_data.get('image')
        
        check_title = models.Technology.objects.filter(title = title).count()
        if check_title == 0:
            create = models.Technology.objects.create(
                title = title,
                image = image,
                uae_image = uae_image
            ).save()

            res = {
                'statuscode' : 200,
                "status":"true",
                'message':'Technology create Succesfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'This Technology already added.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_technology(request):
    if request.method == 'POST':
        all_technology = models.Technology.objects.all()
        serialiser = TechnologySerializer(all_technology, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')




@csrf_exempt
def portfolio_service_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})
        
        title = python_data.get('title')
        
        check_title = models.Service.objects.filter(title = title).count()
        if check_title == 0:
            create = models.Service.objects.create(
                title = title,
            ).save()

            res = {
                'statuscode' : 200,
                "status":"true",
                'message':'PortFolio Service create Succesfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'This Portfolio Service already added.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_portfolio_service(request):
    if request.method == 'POST':
        all_portfolio = models.Service.objects.all()
        serialiser = ServiceSerializer(all_portfolio, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

def _parse_portfolio_bool(value, default=False):
    if isinstance(value, bool):
        return value
    if value in [None, "", "null", "undefined"]:
        return default
    return str(value).strip().lower() in ("true", "1", "yes")


def _parse_portfolio_id_list(value):
    if value in [None, "", "null", "undefined"]:
        return []
    if isinstance(value, list):
        return [int(x) for x in value]
    raw = str(value).strip()
    if raw.startswith('['):
        return [int(x) for x in json.loads(raw)]
    return [int(x.strip()) for x in raw.split(',') if x.strip()]


@csrf_exempt
def portfolio_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        category = python_data.get('category')
        case_study = python_data.get('case_study')
        if case_study in [None, "", "null", "undefined"]:
            case_study = None
        title = python_data.get('title')
        description = python_data.get('description')
        project_duration = python_data.get('project_duration')
        website_link = python_data.get('website_link')
        video_link = python_data.get('video_link')
        ios_link = python_data.get('ios_link')
        android_link = python_data.get('android_link')
        set_sequence = python_data.get('set_sequence')
        features = python_data.get('features')
        is_featured = _parse_portfolio_bool(python_data.get('is_featured'), default=False)
        

        image = python_data.get('image')
        mobile_image = python_data.get('mobile_image')
        
        technology = _parse_portfolio_id_list(python_data.get('technology'))
        service = _parse_portfolio_id_list(python_data.get('service'))
        
        
        check_sequence = models.PortfolioDetail.objects.filter(set_sequence = set_sequence).count()
        if check_sequence == 1:
            get_sequence_id = models.PortfolioDetail.objects.filter(set_sequence = set_sequence).values_list('id', flat=True)[0]
            total_active_sequence = models.PortfolioDetail.objects.filter(status = 'Active').count()
            total_active_sequence = total_active_sequence + 1
            check_total_sequence = models.PortfolioDetail.objects.filter(set_sequence= total_active_sequence).count()
            if check_total_sequence == 1:
                get_total_sequence = models.PortfolioDetail.objects.filter(set_sequence= total_active_sequence).values_list('id', flat=True)[0]
                count_sequence = models.PortfolioDetail.objects.all().count()
                total_sequence = count_sequence + 1
                get_total_sequence = models.PortfolioDetail.objects.get(id= get_total_sequence)
                get_total_sequence.set_sequence = total_sequence
                get_total_sequence.save()

            update_get_sequence = models.PortfolioDetail.objects.get(id = get_sequence_id)
            update_get_sequence.set_sequence = total_active_sequence
            update_get_sequence.save()
        
        else:
            set_sequence = set_sequence

        create = models.PortfolioDetail.objects.create(
            category_id = category,
            case_study_id = case_study,
            title = title,
            description = description,
            features = features,
            project_duration = project_duration,
            website_link = website_link,
            video_link = video_link,
            ios_link = ios_link,
            android_link = android_link,
            set_sequence = set_sequence,
            image = image,
            mobile_image = mobile_image,
            is_featured = is_featured,
            status = 'Active'
        )
        create.save()
        create.technology.set(technology)
        create.service.set(service)

        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'PortFolio create Succesfully.'        
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
        

@csrf_exempt
def portfolio_update(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        id = python_data.get('id')
        category = python_data.get('category')
        title = python_data.get('title')
        description = python_data.get('description')
        project_duration = python_data.get('project_duration')
        website_link = python_data.get('website_link')
        image = python_data.get('image')
        technology = _parse_portfolio_id_list(python_data.get('technology')) if 'technology' in python_data else None
        service = _parse_portfolio_id_list(python_data.get('service')) if 'service' in python_data else None
        set_sequence = python_data.get('set_sequence')
                


        check_id = models.PortfolioDetail.objects.filter(id = id).count()
        if check_id == 1:
            before_sequence = models.PortfolioDetail.objects.filter(id = id).values_list('set_sequence', flat=True)[0]

            update = models.PortfolioDetail.objects.get(id = id)
            update.category_id = python_data.get('category', update.category)
            if 'case_study' in python_data:
                case_study_val = python_data.get('case_study')
                update.case_study_id = None if case_study_val in [None, "", "null", "undefined"] else case_study_val
            update.title = python_data.get('title', update.title)
            update.description = python_data.get('description', update.description)
            update.features = python_data.get('features', update.features)
            
            update.project_duration = python_data.get('project_duration', update.project_duration)
            update.website_link = python_data.get('website_link', update.website_link)
            update.video_link = python_data.get('video_link', update.video_link)
            update.ios_link = python_data.get('ios_link', update.ios_link)
            update.android_link = python_data.get('android_link', update.android_link)
            update.set_sequence = python_data.get('set_sequence', update.set_sequence)
            if 'is_featured' in python_data:
                update.is_featured = _parse_portfolio_bool(python_data.get('is_featured'), default=update.is_featured)
            
            if type(python_data.get('image')) != str:
                update.image = python_data.get('image', update.image)
                
            if type(python_data.get('mobile_image')) != str:
                update.mobile_image = python_data.get('mobile_image', update.mobile_image)
                        
            update.status = python_data.get('status', update.status)
            update.save()
            if technology is not None:
                update.technology.set(technology)
            if service is not None:
                update.service.set(service)

            after_sequence = update.set_sequence

            if before_sequence != after_sequence:
                # print(True)
                check_sequence = models.PortfolioDetail.objects.filter(~Q(id=id), set_sequence = set_sequence).count()
                # print(check_sequence, 'check_sequence')
                if check_sequence == 1:
                    get_sequence_id = models.PortfolioDetail.objects.filter(~Q(id=id), set_sequence = set_sequence).values_list('id', flat=True)[0]
                    # print(get_sequence_id, 'get_sequence_id')
                    update_set_sequence = models.PortfolioDetail.objects.get(id = get_sequence_id)
                    update_set_sequence.set_sequence = before_sequence
                    update_set_sequence.save()


            

            res = {
                'statuscode' : 200,
                "status":"true",
                'message':'PortFolio update Succesfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'Enter Valid ID.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_portfolio_list(request):
    if request.method == 'POST':
        request_data = json.loads(request.body) if request.body else {}
        page_number = int(request_data.get('page_number', 1))
        page_size = int(request_data.get('page_size', 10))
        search = str(request_data.get('search', '') or '').strip()
        status = str(request_data.get('status', '') or '').strip()

        all_portfolio = models.PortfolioDetail.objects.all().order_by('-id')
        if status:
            if status.lower() not in ('active', 'inactive'):
                return HttpResponse(
                    JSONRenderer().render({
                        'statuscode': 400,
                        'status': 'false',
                        'message': "status must be 'Active' or 'Inactive'",
                    }),
                    content_type='application/json',
                    status=400,
                )
            all_portfolio = all_portfolio.filter(status__iexact=status)

        if search:
            all_portfolio = all_portfolio.filter(
                Q(title__icontains=search) |
                Q(slug__icontains=search) |
                Q(project_duration__icontains=search) |
                Q(website_link__icontains=search)
            )
        pagination_list = CustomPagination(all_portfolio, page_number=page_number, page_size=page_size)

        page_items = pagination_list.get_paginated_data()
        data = PortfolioDetailSerializer(page_items, many=True).data
        pagination = pagination_list.get_pagination_response()
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': data,
            'pagination': pagination, 
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def portfolio_list_web(request, slug):
    if request.method == 'POST':
        check_slug = models.Service.objects.filter(slug = slug).count()
        if check_slug == 1:
            all_portfolio = models.PortfolioDetail.objects.select_related('category', 'case_study').filter(service__slug = slug, status = 'Active').order_by('-id')[:3]
            serialiser = PortfolioListSerializer(all_portfolio, many=True).data
            res = {
                'statuscode' : 200,
                "status":"true",
                'data': serialiser   
                # 'data': []   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message': "Enter Valid slug."
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def portfolio_list_by_category(request):
    if request.method == 'POST':
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        category = python_data.get('category')
        page_number = int(python_data.get('page_number', 1))
        page_size = int(python_data.get('page_size', 10))
        check_category = models.PortfolioCategory.objects.filter(id = category).count()
        if check_category == 1:

            all_portfolio = models.PortfolioDetail.objects.select_related('category', 'case_study').filter(category = category, is_featured = False).order_by('-id')
            pagination_list = CustomPagination(all_portfolio, page_number=page_number, page_size=page_size)

            page_items = pagination_list.get_paginated_data()
            data = PortfolioListSerializer(page_items, many=True).data
            pagination = pagination_list.get_pagination_response()

            res = {
                'statuscode' : 200,
                "status":"true",
                'data': data,
                'pagination':pagination   
            }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message': "Enter valid category ID."   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def blog_list(request):
    if request.method == 'POST':
        request_data = json.loads(request.body) if request.body else {}
        page_number = int(request_data.get('page_number', 1))
        page_size = int(request_data.get('page_size', 10))

        get_all_blog = models.BlogDetail.objects.filter(status='Active').order_by('-id')
        pagination_list = CustomPagination(get_all_blog, page_number=page_number, page_size=page_size)

        page_items = pagination_list.get_paginated_data()
        data = BlogDetailSerializer(page_items, many=True).data
        pagination = pagination_list.get_pagination_response()

        res = {
            'status': 'true',
            'statuscode': 200,
            'data': data,
            'pagination': pagination,
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type='application/json')

@csrf_exempt
def portfolio_list(request):
    if request.method == 'POST':
        request_data = json.loads(request.body) if request.body else {}
        page_number = int(request_data.get('page_number', 1))
        page_size = int(request_data.get('page_size', 10))

        all_portfolio = models.PortfolioDetail.objects.select_related('category', 'case_study').filter(status = 'Active', is_featured = False).order_by('set_sequence')
        pagination_list = CustomPagination(all_portfolio, page_number=page_number, page_size=page_size)
        # print(all_portfolio, 'all_portfolio')

        page_items = pagination_list.get_paginated_data()
        data = PortfolioListSerializer(page_items, many=True).data
        pagination = pagination_list.get_pagination_response()

        res = {
            'statuscode' : 200,
            "status":"true",
            'data': data,
            'pagination': pagination,
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def featured_portfolio_list(request):
    if request.method == 'POST':
        all_portfolio = models.PortfolioDetail.objects.select_related('category', 'case_study').filter(status = 'Active', is_featured = True).order_by('set_sequence')
        # print(all_portfolio, 'all_portfolio')
        serialiser = PortfolioListSerializer(all_portfolio, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def blog_details(request, slug):
    if request.method == 'POST':
        check_blog = models.BlogDetail.objects.filter(slug = slug).count()

        if check_blog == 1:
            blog = models.BlogDetail.objects.get(slug = slug)
            serialiser = BlogDetailSlugSerializer(blog)

            blog_id = blog.id
            faq_list = models.FAQDetail.objects.filter(blog = blog_id)
            faq_data = FAQDetailSerializer(faq_list, many=True).data

            res = {
                'statuscode' : 200,
                "status":"true",
                'data': serialiser.data,
                'faq_data':faq_data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message': "Data not found"   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def blog_preview(request, slug):
    if request.method == 'POST':
        check_blog = models.BlogDetail.objects.filter(slug = slug).count()

        if check_blog == 1:
            blog = models.BlogDetail.objects.get(slug = slug)
            res = {
                'statuscode' : 200,
                "status":"true",
                'og_image': "https://service.icode49.com"+blog.og_image.url
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message': "Data not found"   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def testimonial_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        client_name = python_data.get('client_name')
        client_project_name = python_data.get('client_project_name')
        client_project_role = python_data.get('client_project_role')
        client_review = python_data.get('client_review')
        image = python_data.get('image')
        video_url = python_data.get('video_url')
        
        testimonial = models.TestimonialDetail.objects.create(
            client_name = client_name,
            client_project_name = client_project_name,
            client_project_role = client_project_role,
            client_review = client_review,
            image = image,
            video_url = video_url,
            status = 'Active'
        )
        testimonial.save()

        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Testimonial create Succesfully.'        
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def testimonial_update(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        id = python_data.get('id')
        client_name = python_data.get('client_name')
        client_project_name = python_data.get('client_project_name')
        client_project_role = python_data.get('client_project_role')
        client_review = python_data.get('client_review')
        image = python_data.get('image')
        video_url = python_data.get('video_url')
        

        check_id = models.TestimonialDetail.objects.filter(id = id).count()
        if check_id == 1:
            
            update = models.TestimonialDetail.objects.get(id = id)
            update.client_name = python_data.get('client_name', update.client_name)
            update.client_project_name = python_data.get('client_project_name', update.client_project_name)
            update.client_project_role = python_data.get('client_project_role', update.client_project_role)
            update.client_review = python_data.get('client_review', update.client_review)
            if type(python_data.get('image')) != str:
                update.image = python_data.get('image', update.image)
            
            update.video_url = python_data.get('video_url', update.video_url)
            update.status = python_data.get('status', update.status)
            update.save()

            res = {
                'statuscode' : 200,
                "status":"true",
                'message':'Testimonial update Succesfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'Enter Valid ID.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_testimonial_list(request):
    if request.method == 'POST':
        all_testimonial = models.TestimonialDetail.objects.filter(status = 'Active')
        serialiser = TestimonialDetailSerializer(all_testimonial, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def testimonial_list(request):
    if request.method == 'POST':
        all_testimonial = models.TestimonialDetail.objects.all().order_by('-id')
        serialiser = TestimonialDetailSerializer(all_testimonial, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def department_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})
        
        title = python_data.get('title')
        
        check_title = models.HiringDepartment.objects.filter(title = title).count()
        if check_title == 0:
            create = models.HiringDepartment.objects.create(
                title = title,
            ).save()

            res = {
                'statuscode' : 200,
                "status":"true",
                'message':'Department create Succesfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'This Department already added.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def all_department_list(request):
    if request.method == 'POST':
        all_testimonial = models.HiringDepartment.objects.all().order_by('id')
        serialiser = HiringDepartmentSerializer(all_testimonial, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def hiring_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        position_name = python_data.get('position_name')
        department = python_data.get('department')
        description = python_data.get('description')
        available_position_count = python_data.get('available_position_count')
        posted_on = python_data.get('posted_on')
        required_experience = python_data.get('required_experience')
        
        hiring = models.HiringDetail.objects.create(
            position_name = position_name,
            department_id = department,
            description = description,
            available_position_count = available_position_count,
            posted_on = posted_on,
            required_experience = required_experience,
            status = 'Active'
        )
        hiring.save()

        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Hiring create Succesfully.'        
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def hiring_update(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})

        id = python_data.get('id')
        position_name = python_data.get('position_name')
        department = python_data.get('department')
        description = python_data.get('description')
        available_position_count = python_data.get('available_position_count')
        posted_on = python_data.get('posted_on')
        required_experience = python_data.get('required_experience')
        

        check_id = models.HiringDetail.objects.filter(id = id).count()
        if check_id == 1:
            
            update = models.HiringDetail.objects.get(id = id)
            update.position_name = python_data.get('position_name', update.position_name)
            update.department_id = python_data.get('department', update.department)
            update.description = python_data.get('description', update.description)
            update.available_position_count = python_data.get('available_position_count', update.available_position_count)
            update.posted_on = python_data.get('posted_on', update.posted_on)
            
            update.required_experience = python_data.get('required_experience', update.required_experience)
            update.status = python_data.get('status', update.status)
            update.save()

            res = {
                'statuscode' : 200,
                "status":"true",
                'message':'Hiring update Succesfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'Enter Valid ID.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def all_hiring_list(request):
    if request.method == 'POST':
        all_hiring = models.HiringDetail.objects.all().order_by('-id')
        serialiser = HiringDetailSerializer(all_hiring, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def active_hiring_list(request):
    if request.method == 'POST':
        all_hiring = models.HiringDetail.objects.filter(status = 'Active').order_by('-id')
        serialiser = HiringDetailSerializer(all_hiring, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def department_wise_hiring_list(request):
    if request.method == 'POST':
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        department = python_data.get('department')
        # print(department, 'department')
        check_department = models.HiringDepartment.objects.filter(id =department).count()
        # print(check_department, 'check_departmentcheck_department')
        if check_department == 1:
            all_hiring = models.HiringDetail.objects.filter(department = department, status = 'Active').order_by('-id')
            serialiser = HiringDetailSerializer(all_hiring, many=True)
            res = {
                'statuscode' : 200,
                "status":"true",
                'data': serialiser.data   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'Enter Valid ID.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def apply_for_hiring(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})

        # print("python_data----apply_for_hiring-->",python_data)


        hiring = python_data.get('hiring')
        name = python_data.get('name')
        email = python_data.get('email')
        phone_number = python_data.get('phone_number')
        resume = python_data.get('resume')
        
        hiring = models.JobHiringDetail.objects.create(
            hiring_id = hiring,
            name = name,
            email = email,
            phone_number = phone_number,
            resume = resume,
            status = 'Active'
        )
        hiring.save()

        context = {'firstname': name}
        context_us = {'firstname':name, 'mobile_number':phone_number, 'email':email, 'position':hiring.hiring.position_name, 'resume_url':"https://service.icode49.com"+hiring.resume.url}

        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Job Hiring create Succesfully.',
            'email_type':'career',
            'email':email,
            'context':context,
            'context_us':context_us,
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def apply_for_hiring_list(request):
    if request.method == 'POST':
        all_hiring = models.JobHiringDetail.objects.all().order_by('-id')
        serialiser = JobHiringDetailSerializer(all_hiring, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')




@csrf_exempt
def mail_send_test(request):    
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)

    email = python_data.get('email')
    # print(python_data, 'python_data')
    
    conf = settings.EMAIL_CONFIGS['support']

    connection = EmailBackend(
        host=conf['EMAIL_HOST'],
        port=conf['EMAIL_PORT'],
        username=conf['EMAIL_HOST_USER'],
        password=conf['EMAIL_HOST_PASSWORD'],
        use_tls=conf['EMAIL_USE_TLS'],
        use_ssl=conf['EMAIL_USE_SSL'],
        fail_silently=False,
    )
    # print(connection, 'connection')
    htmlgen = "Hi there, this is a test email from our Django app using GoDaddy SMTP."

    send_mail(
        subject='Thank You for Reaching Out!',
        message=htmlgen,
        from_email=conf['EMAIL_HOST_USER'],
        recipient_list=[email],
        connection=connection,
        fail_silently=False,
    )


    # htmlgen = get_template("contact_us_user.html").render(context)    
    # send_mail('Thank You for Reaching Out!',"password",f'Regal Streaming Solutions <{GODADDY_EMAIL}>',[email], fail_silently=False, html_message=htmlgen)
    # htmlgen_us = get_template("contact_to_us.html").render(context_us)
    # send_mail('📥 New OTT Solution Inquiry Received',"password",f'Regal Streaming Solutions <{GODADDY_EMAIL}>',[GODADDY_EMAIL], fail_silently=False, html_message=htmlgen_us)
    res = {
        'statuscode' : 200,
        "status":"true",
        'message':'Done',
        }
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def site_share(request):
    res={
        'statuscode' : 200,
        "status":"true",
        'image':'https://service.icode49.com/media/icode49.png'
    }
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')




@csrf_exempt
def faq_create(request):    
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)

    blog = python_data.get('blog')
    question = python_data.get('question')
    answer = python_data.get('answer')
    check_blog = models.BlogDetail.objects.filter(id = blog).count()
    if check_blog == 1:
    

        faq_create = models.FAQDetail.objects.create(
            blog_id = blog,
            question = question,
            answer = answer,
            status = "Active",
        ).save()

    
        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Done',
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        res = {
            'statuscode' : 406,
            "status":"true",
            'message':'Something went wrong.',
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def active_blog_list(request):
    if request.method == 'POST':
        get_all_blog = models.BlogDetail.objects.filter(status='Active').order_by('-id')
        serialiser = BlogDataSerializer(get_all_blog, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def all_faq_list(request):
    if request.method == 'POST':
        request_data = json.loads(request.body) if request.body else {}
        page_number = int(request_data.get('page_number', 1))
        page_size = int(request_data.get('page_size', 10))
        search = str(request_data.get('search', '') or '').strip()
        status = str(request_data.get('status', '') or '').strip()

        faq_list = models.FAQDetail.objects.all().order_by('-id')
        if status:
            if status.lower() not in ('active', 'inactive'):
                return HttpResponse(
                    JSONRenderer().render({
                        'statuscode': 400,
                        'status': 'false',
                        'message': "status must be 'Active' or 'Inactive'",
                    }),
                    content_type='application/json',
                    status=400,
                )
            faq_list = faq_list.filter(status__iexact=status)

        if search:
            faq_list = faq_list.filter(
                Q(question__icontains=search) |
                Q(answer__icontains=search) |
                Q(blog__title__icontains=search)
            )
        pagination_list = CustomPagination(faq_list, page_number=page_number, page_size=page_size)

        page_items = pagination_list.get_paginated_data()
        data = FAQDetailSerializer(page_items, many=True).data
        pagination = pagination_list.get_pagination_response()
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': data,
            'pagination': pagination,
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def faq_update(request):
    if request.method == 'POST':
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)

        id = python_data.get('id')
        blog = python_data.get('blog')

        check_faq = models.FAQDetail.objects.filter(id = id).count()
        if check_faq == 1:
            
            
            faq_update = models.FAQDetail.objects.get(id = id)
            faq_update.question = python_data.get('question',faq_update.question)
            faq_update.answer = python_data.get('answer',faq_update.answer)
            faq_update.status = python_data.get('status',faq_update.status)
            faq_update.save()

            res = {
                'statuscode' : 200,
                "status":"true",
                'message': "FAQ Update successfully."   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def page_link_data(request):
    if request.method == 'POST':
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)

        page_link = python_data.get('page_link')
        if page_link.endswith('/'):
            page_link = page_link[:-1]
        

        check_page = models.PageLinkOGData.objects.filter(page_link = page_link).count()
        if check_page == 1:
            page_data = models.PageLinkOGData.objects.get(page_link = page_link)
            serialiser = PageLinkOGDataSerializer(page_data)
            
            res = {
                'statuscode' : 200,
                "status":"true",
                'data': serialiser.data   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"true",
                'message': 'Not found'   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def uae_blog_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})
        
        # print(python_data, 'python_data')

        category = python_data.get('category')
        title = python_data.get('title')
        poster = python_data.get('poster', None)
        poster_alt = python_data.get('poster_alt', None)
        image = python_data.get('image', None)
        image_alt = python_data.get('image_alt', None)
        description = python_data.get('description', None)
        author = python_data.get('author', None)
        publish_date = python_data.get('publish_date', None)
        read_time = python_data.get('read_time', None)
        seo_title = python_data.get('seo_title', None)
        seo_description = python_data.get('seo_description', None)
        seo_keywords = python_data.get('seo_keywords', None)
        og_title = python_data.get('og_title', None)
        og_description = python_data.get('og_description', None)
        og_image = python_data.get('og_image', None)
        og_type = python_data.get('og_type', None)
        og_image_alt = python_data.get('og_image_alt', None)
        service = python_data.get('service', None)
        slug = python_data.get('slug', None)

        if service not in [None,"","null"]:
            try:
                service = [int(x) for x in service.split(',')]
            except Exception as e:

                service = json.loads(service)


        blog = models.UaeBlogDetail.objects.create(
            category_id = category,
            title = title,
            poster = poster,
            poster_alt = poster_alt,
            image = image,
            image_alt = image_alt,
            description = description,
            author = author,
            publish_date = publish_date,
            read_time = read_time,
            seo_title = seo_title,
            seo_description = seo_description,
            seo_keywords = seo_keywords,
            og_title = og_title,
            og_description = og_description,
            og_image = og_image,
            og_type = og_type,
            og_image_alt = og_image_alt,
            slug = slug,
            status = 'Active'
        )
        blog.save()
        blog.service.set(service)

        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Blog Added Succesfully.'        
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def uae_blog_update(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        id = python_data.get('id')
        service = python_data.get('service', None)

        if service not in [None,"","null"]:
            try:
                service = [int(x) for x in service.split(',')]
            except Exception as e:

                service = json.loads(service)
        
        # print(python_data, 'python_data')
        blog_update = models.UaeBlogDetail.objects.get(id = id)
        blog_update.category_id = python_data.get('category', blog_update.category_id)
        blog_update.title = python_data.get('title', blog_update.title)
        if type(python_data.get('poster')) != str:
            blog_update.poster = python_data.get('poster', blog_update.poster)
        blog_update.poster_alt = python_data.get('poster_alt', blog_update.poster_alt)
        
        if type(python_data.get('image')) != str:
            blog_update.image = python_data.get('image', blog_update.image)
        blog_update.image_alt = python_data.get('image_alt', blog_update.image_alt)
        blog_update.description = python_data.get('description', blog_update.description)
        blog_update.author = python_data.get('author', blog_update.author)
        blog_update.publish_date = python_data.get('publish_date', blog_update.publish_date)
        blog_update.read_time = python_data.get('read_time', blog_update.read_time)
        blog_update.seo_title = python_data.get('seo_title', blog_update.seo_title)
        blog_update.seo_description = python_data.get('seo_description', blog_update.seo_description)
        blog_update.seo_keywords = python_data.get('seo_keywords', blog_update.seo_keywords)
        blog_update.og_title = python_data.get('og_title', blog_update.og_title)
        blog_update.og_description = python_data.get('og_description', blog_update.og_description)
        if type(python_data.get('og_image')) != str:
            blog_update.og_image = python_data.get('og_image', blog_update.og_image)
        
        blog_update.og_type = python_data.get('og_type', blog_update.og_type)
        blog_update.og_image_alt = python_data.get('og_image_alt', blog_update.og_image_alt)
        blog_update.status =  python_data.get('status', blog_update.status)
        blog_update.slug =  python_data.get('slug', blog_update.slug)
        blog_update.save()
        blog_update.service.set(service)


        
        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Blog Update Succesfully.'        
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def uae_blog_list(request):
    if request.method == 'POST':
        get_all_blog = models.UaeBlogDetail.objects.all().order_by('-id')
        serialiser = UAEBlogListSerializer(get_all_blog, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



# @csrf_exempt
# def uae_blog_list(request):
#     if request.method == 'POST':

#         json_data = request.body
#         stream = io.BytesIO(json_data)
#         python_data = JSONParser().parse(stream)

#         # Pagination parameters
#         page_number = max(int(python_data.get('page_number', 1)), 1)
#         row_size = max(int(python_data.get('row_size', 10)), 1)

#         last_row = row_size * page_number
#         first_row = last_row - row_size

#         # Get all blogs
#         get_all_blog = models.UaeBlogDetail.objects.all().order_by('-id')

#         # Total count
#         total_count = get_all_blog.count()

#         # Apply pagination
#         batch_blog_list = get_all_blog[first_row:last_row]

#         # Serialize data
#         serializer = UAEBlogListSerializer(
#             batch_blog_list,
#             many=True
#         )

#         res = {
#             'statuscode': 200,
#             'status': 'true',
#             'data': serializer.data,
#             'total_count': total_count,
#             'page_number': page_number,
#             'row_size': row_size
#         }

#         json_data = JSONRenderer().render(res)

#         return HttpResponse(
#             json_data,
#             content_type='application/json',
#             status=200
#         )



@csrf_exempt
def uae_portfolio_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        category = python_data.get('category')
        title = python_data.get('title')
        description = python_data.get('description')
        project_duration = python_data.get('project_duration')
        website_link = python_data.get('website_link')
        video_link = python_data.get('video_link')
        ios_link = python_data.get('ios_link')
        android_link = python_data.get('android_link')
        set_sequence = python_data.get('set_sequence')
        

        image = python_data.get('image')
        technology = _parse_portfolio_id_list(python_data.get('technology'))
        service = _parse_portfolio_id_list(python_data.get('service'))
        
        
        check_sequence = models.UaePortfolioDetail.objects.filter(set_sequence = set_sequence).count()
        if check_sequence == 1:
            get_sequence_id = models.UaePortfolioDetail.objects.filter(set_sequence = set_sequence).values_list('id', flat=True)[0]
            total_active_sequence = models.UaePortfolioDetail.objects.filter(status = 'Active').count()
            total_active_sequence = total_active_sequence + 1
            check_total_sequence = models.UaePortfolioDetail.objects.filter(set_sequence= total_active_sequence).count()
            if check_total_sequence == 1:
                get_total_sequence = models.UaePortfolioDetail.objects.filter(set_sequence= total_active_sequence).values_list('id', flat=True)[0]
                count_sequence = models.UaePortfolioDetail.objects.all().count()
                total_sequence = count_sequence + 1
                get_total_sequence = models.UaePortfolioDetail.objects.get(id= get_total_sequence)
                get_total_sequence.set_sequence = total_sequence
                get_total_sequence.save()

            update_get_sequence = models.UaePortfolioDetail.objects.get(id = get_sequence_id)
            update_get_sequence.set_sequence = total_active_sequence
            update_get_sequence.save()
        
        else:
            set_sequence = set_sequence

        create = models.UaePortfolioDetail.objects.create(
            category_id = category,
            title = title,
            description = description,
            project_duration = project_duration,
            website_link = website_link,
            video_link = video_link,
            ios_link = ios_link,
            android_link = android_link,
            set_sequence = set_sequence,
            image = image,
            status = 'Active'
        )
        create.save()
        create.technology.set(technology)
        create.service.set(service)

        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'PortFolio create Succesfully.'        
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
        
@csrf_exempt
def uae_portfolio_update(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        id = python_data.get('id')
        category = python_data.get('category')
        title = python_data.get('title')
        description = python_data.get('description')
        project_duration = python_data.get('project_duration')
        website_link = python_data.get('website_link')
        image = python_data.get('image')
        technology = _parse_portfolio_id_list(python_data.get('technology')) if 'technology' in python_data else None
        service = _parse_portfolio_id_list(python_data.get('service')) if 'service' in python_data else None
        set_sequence = python_data.get('set_sequence')



        check_id = models.UaePortfolioDetail.objects.filter(id = id).count()
        if check_id == 1:
            before_sequence = models.UaePortfolioDetail.objects.filter(id = id).values_list('set_sequence', flat=True)[0]

            update = models.UaePortfolioDetail.objects.get(id = id)
            update.category_id = python_data.get('category', update.category)
            update.title = python_data.get('title', update.title)
            update.description = python_data.get('description', update.description)
            update.project_duration = python_data.get('project_duration', update.project_duration)
            update.website_link = python_data.get('website_link', update.website_link)
            update.video_link = python_data.get('video_link', update.video_link)
            update.ios_link = python_data.get('ios_link', update.ios_link)
            update.android_link = python_data.get('android_link', update.android_link)
            update.set_sequence = python_data.get('set_sequence', update.set_sequence)
            if type(python_data.get('image')) != str:
                update.image = python_data.get('image', update.image)
            
            update.status = python_data.get('status', update.status)
            update.save()
            if technology is not None:
                update.technology.set(technology)
            if service is not None:
                update.service.set(service)

            after_sequence = update.set_sequence

            if before_sequence != after_sequence:
                # print(True)
                check_sequence = models.UaePortfolioDetail.objects.filter(~Q(id=id), set_sequence = set_sequence).count()
                # print(check_sequence, 'check_sequence')
                if check_sequence == 1:
                    get_sequence_id = models.UaePortfolioDetail.objects.filter(~Q(id=id), set_sequence = set_sequence).values_list('id', flat=True)[0]
                    # print(get_sequence_id, 'get_sequence_id')
                    update_set_sequence = models.UaePortfolioDetail.objects.get(id = get_sequence_id)
                    update_set_sequence.set_sequence = before_sequence
                    update_set_sequence.save()


            

            res = {
                'statuscode' : 200,
                "status":"true",
                'message':'PortFolio update Succesfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'Enter Valid ID.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def uae_portfolio_list(request):
    if request.method == 'POST':
        all_portfolio = models.UaePortfolioDetail.objects.all().order_by('-id')
        serialiser = UaePortfolioDetailSerializer(all_portfolio, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def uae_testimonial_create(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        client_name = python_data.get('client_name')
        client_project_name = python_data.get('client_project_name')
        client_project_role = python_data.get('client_project_role')
        client_review = python_data.get('client_review')
        image = python_data.get('image')
        video_url = python_data.get('video_url')
        
        testimonial = models.UaeTestimonialDetail.objects.create(
            client_name = client_name,
            client_project_name = client_project_name,
            client_project_role = client_project_role,
            client_review = client_review,
            image = image,
            video_url = video_url,
            status = 'Active'
        )
        testimonial.save()

        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Testimonial create Succesfully.'        
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def uae_testimonial_update(request):
    if request.method == 'POST':
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})


        id = python_data.get('id')
        client_name = python_data.get('client_name')
        client_project_name = python_data.get('client_project_name')
        client_project_role = python_data.get('client_project_role')
        client_review = python_data.get('client_review')
        image = python_data.get('image')
        video_url = python_data.get('video_url')
        

        check_id = models.UaeTestimonialDetail.objects.filter(id = id).count()
        if check_id == 1:
            
            update = models.UaeTestimonialDetail.objects.get(id = id)
            update.client_name = python_data.get('client_name', update.client_name)
            update.client_project_name = python_data.get('client_project_name', update.client_project_name)
            update.client_project_role = python_data.get('client_project_role', update.client_project_role)
            update.client_review = python_data.get('client_review', update.client_review)
            if type(python_data.get('image')) != str:
                update.image = python_data.get('image', update.image)
            
            update.video_url = python_data.get('video_url', update.video_url)
            update.status = python_data.get('status', update.status)
            update.save()

            res = {
                'statuscode' : 200,
                "status":"true",
                'message':'Testimonial update Succesfully.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message':'Enter Valid ID.'        
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def uae_testimonial_list(request):
    if request.method == 'POST':
        all_testimonial = models.UaeTestimonialDetail.objects.filter(status = 'Active').order_by('-id')
        serialiser = UaeTestimonialDetailSerializer(all_testimonial, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_uae_testimonial_list(request):
    if request.method == 'POST':
        all_testimonial = models.UaeTestimonialDetail.objects.all()
        serialiser = UaeTestimonialDetailSerializer(all_testimonial, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def uae_blog_detail(request, slug):
    if request.method == 'POST':
        check_blog = models.UaeBlogDetail.objects.filter(slug = slug).count()

        if check_blog == 1:
            blog = models.UaeBlogDetail.objects.get(slug = slug)
            serialiser = UAEBlogListSerializer(blog)

            blog_id = blog.id
            # faq_list = models.FAQDetail.objects.filter(blog = blog_id)
            # faq_data = FAQDetailSerializer(faq_list, many=True).data

            res = {
                'statuscode' : 200,
                "status":"true",
                'data': serialiser.data,
                # 'faq_data':faq_data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message': "Data not found"   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def uae_blog_list_web(request, slug):
    if request.method == 'POST':
        check_slug = models.Service.objects.filter(slug = slug).count()
        if check_slug == 1:
            all_blog = models.UaeBlogDetail.objects.filter(service__slug = slug, status='Active').order_by('-id')[:2]
            serialiser = UAEBlogListSerializer(all_blog, many=True)
            res = {
                'statuscode' : 200,
                "status":"true",
                'data': serialiser.data   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message': "Enter Valid slug."
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def uae_contact_us_form(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    firstname = python_data.get('firstname')
    lastname = python_data.get('lastname')
    mobile_number = python_data.get('mobile_number')
    email = python_data.get('email')
    country_code = python_data.get('country_code')
    message = python_data.get('message')
    ip_address = python_data.get('ip_address')

    if ip_address != "122.167.187.175":
        contact_us = models.UAEContactUs.objects.create(
            firstname = firstname,
            lastname = lastname,
            mobile_number = mobile_number,
            email = email,
            country_code = country_code,
            message = message,
            ip_address=ip_address
        ).save()
        
        address = ''
        if ip_address != None:
            response = requests.get(f'https://ipinfo.io/{ip_address}/json')
            data = response.json()
            address = data.get('city') + ', ' + data.get('region') + ', ' + data.get('country')


        context = {'firstname': firstname}
        context_us = {'firstname':firstname,'lastname':lastname,'mobile_number':mobile_number,'email':email,'message': message, 'ip_address':ip_address, 'address':address}

        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Done',
            'context': context,
            'context_us':context_us,
            'email':email,
            'email_type':'contact'
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        res = {
            'statuscode' : 200,
            "status":"true",
            'message':'Done'
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_uae_contact_us_data(request):
    if request.method == 'POST':
        get_all_contact = models.UAEContactUs.objects.all()
        serialiser = UAEContactUsSerializer(get_all_contact, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def uae_portfolio_list_web(request, slug):
    if request.method == 'POST':
        check_slug = models.Service.objects.filter(slug = slug).count()
        if check_slug == 1:
            all_portfolio = models.UaePortfolioDetail.objects.filter(service__slug = slug, status = 'Active').order_by('-id')[:2]
            serialiser = UaePortfolioDetailSerializer(all_portfolio, many=True).data
            res = {
                'statuscode' : 200,
                "status":"true",
                'data': serialiser   
                # 'data': []   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"false",
                'message': "Enter Valid slug."
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def page_link_data_uae(request):
    if request.method == 'POST':
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)

        page_link = python_data.get('page_link')
        if page_link.endswith('/'):
            page_link = page_link[:-1]
        

        check_page = models.UaePageLinkOGData.objects.filter(page_link = page_link).count()
        if check_page == 1:
            page_data = models.UaePageLinkOGData.objects.get(page_link = page_link)
            serialiser = UaePageLinkOGDataSerializer(page_data)
            
            res = {
                'statuscode' : 200,
                "status":"true",
                'data': serialiser.data   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"true",
                'message': 'Not found'   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')


def _match_existing_image(raw_value, existing_names):
    """Return matching stored relative path if raw_value refers to an existing media file."""
    if not isinstance(raw_value, str):
        return None
    cleaned = raw_value.strip()
    if not cleaned:
        return None
    for name in existing_names:
        if cleaned == name or cleaned.endswith(name):
            return name
    return None


def _resolve_nested_images(items, existing_by_id, image_attr, file_indices):
    """Preserve existing nested images when kept by URL/path or matching child ID."""
    preserved = {}
    existing_names = set(existing_by_id.values())

    for idx, item in enumerate(items):
        if not isinstance(item, dict) or idx in file_indices:
            continue

        if image_attr in item:
            val = item[image_attr]
            if val in ('', None, 'null'):
                item[image_attr] = None
            else:
                matched_name = _match_existing_image(val, existing_names)
                if matched_name:
                    preserved[idx] = matched_name
                    item.pop(image_attr, None)
        else:
            raw_child_id = item.get('id')
            try:
                child_id = int(raw_child_id) if raw_child_id is not None else None
            except (TypeError, ValueError):
                child_id = None
            if child_id in existing_by_id:
                preserved[idx] = existing_by_id[child_id]

    return preserved


def _parse_case_study_payload(request, instance=None):
    """Parse multipart/JSON CaseStudy payload and attach uploaded or preserved images."""
    if hasattr(request.data, 'dict'):
        data = request.data.dict()
    else:
        data = dict(request.data)

    dynamic_fields = ['counters', 'challenge_points', 'solution_steps', 'outcomes', 'tech_categories']
    for field in dynamic_fields:
        value = data.get(field)
        if isinstance(value, str):
            try:
                data[field] = json.loads(value)
            except json.JSONDecodeError:
                raise ValidationError({field: 'Invalid JSON format.'})

    for field in ('solution_steps', 'outcomes'):
        if field in data and not isinstance(data[field], list):
            raise ValidationError({field: 'Must be a JSON array.'})

    nested_indexed_patterns = [
        (re.compile(r'^(?:solution_steps\[(\d+)\]\.(?:step_image|stepImage|image)|solution_steps\[(\d+)\]\[(?:step_image|stepImage|image)\]|solution_steps\.(\d+)\.(?:step_image|stepImage|image)|(?:step_image|step_images|solution_step_image|solution_step_images)\[(\d+)\]|(?:step_image|solution_step_image)_(\d+))$'), 'solution_steps', 'step_image', 'Invalid solution step index.'),
        (re.compile(r'^(?:outcomes\[(\d+)\]\.(?:icon_image|iconImage|image)|outcomes\[(\d+)\]\[(?:icon_image|iconImage|image)\]|outcomes\.(\d+)\.(?:icon_image|iconImage|image)|(?:icon_image|icon_images|outcome_image|outcome_images|outcome_icon_image)\[(\d+)\]|(?:icon_image|outcome_image)_(\d+))$'), 'outcomes', 'icon_image', 'Invalid outcome index.'),
    ]
    nested_list_keys = {
        'step_image': ('solution_steps', 'step_image', 'Invalid solution step index.'),
        'step_images': ('solution_steps', 'step_image', 'Invalid solution step index.'),
        'icon_image': ('outcomes', 'icon_image', 'Invalid outcome index.'),
        'icon_images': ('outcomes', 'icon_image', 'Invalid outcome index.'),
        'outcome_image': ('outcomes', 'icon_image', 'Invalid outcome index.'),
        'outcome_images': ('outcomes', 'icon_image', 'Invalid outcome index.'),
    }
    uploaded_nested_indices = {'solution_steps': set(), 'outcomes': set()}

    for raw_key in request.FILES.keys():
        key = raw_key.strip()
        if key in nested_list_keys:
            list_field, attr_name, error_msg = nested_list_keys[key]
            items = data.setdefault(list_field, [])
            for index, uploaded_file in enumerate(request.FILES.getlist(raw_key)):
                if index >= len(items) or not isinstance(items[index], dict):
                    raise ValidationError({key: error_msg})
                items[index][attr_name] = uploaded_file
                uploaded_nested_indices[list_field].add(index)
            data.pop(raw_key, None)
            continue

        uploaded_file = request.FILES[raw_key]
        matched_nested = False
        for pattern, list_field, attr_name, error_msg in nested_indexed_patterns:
            match = pattern.fullmatch(key)
            if match:
                index = int(next(g for g in match.groups() if g is not None))
                items = data.setdefault(list_field, [])
                if index >= len(items) or not isinstance(items[index], dict):
                    raise ValidationError({key: error_msg})
                items[index][attr_name] = uploaded_file
                uploaded_nested_indices[list_field].add(index)
                data.pop(raw_key, None)
                matched_nested = True
                break
        if not matched_nested:
            data[key] = uploaded_file

    preserved_step_images = {}
    preserved_outcome_images = {}

    if instance is not None:
        top_level_image_fields = (
            'og_image',
            'banner_image',
            'challenge_card_image',
            'solution_card_image',
            'product_illustration_image',
        )
        for field in top_level_image_fields:
            if field in request.FILES or field not in data:
                continue
            val = data[field]
            if val in ('', None, 'null'):
                data[field] = None
            else:
                existing_file = getattr(instance, field)
                existing_names = {existing_file.name} if existing_file and existing_file.name else set()
                if _match_existing_image(val, existing_names):
                    data.pop(field, None)

        if 'solution_steps' in data:
            existing_steps = {
                s.id: s.step_image.name
                for s in instance.solution_steps.all()
                if s.step_image and s.step_image.name
            }
            preserved_step_images = _resolve_nested_images(
                data['solution_steps'], existing_steps, 'step_image', uploaded_nested_indices['solution_steps']
            )

        if 'outcomes' in data:
            existing_outcomes = {
                o.id: o.icon_image.name
                for o in instance.outcomes.all()
                if o.icon_image and o.icon_image.name
            }
            preserved_outcome_images = _resolve_nested_images(
                data['outcomes'], existing_outcomes, 'icon_image', uploaded_nested_indices['outcomes']
            )

    return data, preserved_step_images, preserved_outcome_images


class CaseStudyCreateAPIView(APIView):
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def post(self, request):
        try:
            data, _, _ = _parse_case_study_payload(request)
            serializer = CaseStudyCreateSerializer(data=data, context={'request': request})

            if serializer.is_valid():
                serializer.save()
                return Response({'success': True, 'error': False, 'statuscode': 201, 'message': 'Case study created successfully.'}, status=status.HTTP_201_CREATED)
            return Response({'success': False, 'error': True, 'statuscode': 400, 'message': 'Validation failed.', 'data': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        except ValidationError as e:
            return Response({'success': False, 'error': True, 'statuscode': 400, 'message': 'Validation failed.', 'data': e.detail}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            print(f"Error occurred: {e}")
            return Response({'success': False, 'error': True, 'statuscode': 500, 'message': 'Something went wrong.'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


def _get_case_study_with_related(**filters):
    return (
        models.CaseStudy.objects
        .prefetch_related(
            'counters',
            'challenge_points',
            'solution_steps__bullet_points',
            'outcomes',
            'tech_categories',
        )
        .filter(**filters)
        .first()
    )


class CaseStudyAPIView(APIView):
    """Fetch, update, or delete case studies."""
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get(self, request, pk=None):
        try:
            case_study_id = pk if pk is not None else request.query_params.get('id')

            if case_study_id is not None and str(case_study_id).strip() != '':
                try:
                    case_study_id = int(case_study_id)
                except (TypeError, ValueError):
                    return Response(
                        {'success': False, 'error': True, 'statuscode': 400, 'message': 'Invalid case study ID.'},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                case_study = _get_case_study_with_related(pk=case_study_id)
                if not case_study:
                    return Response(
                        {'success': False, 'error': True, 'statuscode': 404, 'message': 'Case study not found.'},
                        status=status.HTTP_404_NOT_FOUND,
                    )

                serializer = CaseStudyCreateSerializer(case_study, context={'request': request})
                return Response(
                    {
                        'success': True,
                        'error': False,
                        'statuscode': 200,
                        'message': 'Case study details fetched successfully.',
                        'data': serializer.data,
                    },
                    status=status.HTTP_200_OK,
                )

            raw_page = request.query_params.get('page') or request.query_params.get('page_number') or 1
            raw_page_size = (
                request.query_params.get('page_size')
                or request.query_params.get('limit')
                or request.query_params.get('row_size')
                or 10
            )

            try:
                page = int(raw_page)
                page_size = int(raw_page_size)
            except (TypeError, ValueError):
                return Response(
                    {'success': False, 'error': True, 'statuscode': 400, 'message': 'Invalid pagination parameters.'},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            if page < 1 or page_size < 1:
                return Response(
                    {'success': False, 'error': True, 'statuscode': 400, 'message': 'page and page_size must be greater than 0.'},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            page_size = min(page_size, 100)
            offset = (page - 1) * page_size

            case_studies = models.CaseStudy.objects.only(
                'id', 'main_title', 'slug', 'industry_value', 'status', 'updated_at'
            ).order_by('-updated_at', '-id')

            raw_status = request.query_params.get('status')
            if raw_status is not None:
                status_val = raw_status.strip().lower()
                if status_val in ('', 'all'):
                    pass
                elif status_val in ('true', '1', 'published', 'active'):
                    case_studies = case_studies.filter(status=True)
                elif status_val in ('false', '0', 'draft', 'unpublished', 'inactive'):
                    case_studies = case_studies.filter(status=False)
                else:
                    return Response(
                        {'success': False, 'error': True, 'statuscode': 400, 'message': 'Invalid status filter.'},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

            search = (request.query_params.get('search') or request.query_params.get('q') or '').strip()
            if search:
                case_studies = case_studies.filter(
                    Q(main_title__icontains=search)
                    | Q(slug__icontains=search)
                    | Q(industry_value__icontains=search)
                )

            total_count = case_studies.count()
            total_pages = (total_count + page_size - 1) // page_size if total_count else 0
            paginated_qs = case_studies[offset:offset + page_size]

            serializer = CaseStudyListSerializer(paginated_qs, many=True)
            return Response(
                {
                    'success': True,
                    'error': False,
                    'statuscode': 200,
                    'message': 'Case study list fetched successfully.',
                    'data': serializer.data,
                    'pagination': {
                        'total_count': total_count,
                        'total_pages': total_pages,
                        'current_page': page,
                        'page_size': page_size,
                        'has_next': page < total_pages,
                        'has_previous': page > 1 and total_pages > 0,
                    },
                },
                status=status.HTTP_200_OK,
            )
        except Exception as e:
            print(f"Error occurred: {e}")
            return Response(
                {'success': False, 'error': True, 'statuscode': 500, 'message': 'Something went wrong.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request, pk=None):
        return _update_case_study(request, pk=pk, partial=False)

    def patch(self, request, pk=None):
        return _update_case_study(request, pk=pk, partial=True)

    def delete(self, request, pk=None):
        return _delete_case_study(request, pk=pk)


def _collect_case_study_images(case_study):
    """Collect (storage, file_name) pairs for all images on a case study and its children."""
    images = []
    top_level_fields = (
        'og_image',
        'banner_image',
        'challenge_card_image',
        'solution_card_image',
        'product_illustration_image',
    )
    for field_name in top_level_fields:
        field_file = getattr(case_study, field_name)
        if field_file and field_file.name:
            images.append((field_file.storage, field_file.name))

    for step in case_study.solution_steps.all():
        if step.step_image and step.step_image.name:
            images.append((step.step_image.storage, step.step_image.name))

    for outcome in case_study.outcomes.all():
        if outcome.icon_image and outcome.icon_image.name:
            images.append((outcome.icon_image.storage, outcome.icon_image.name))

    return images


def _delete_storage_files(files):
    """Delete collected files from Django media storage."""
    for storage, file_name in files:
        try:
            if file_name and storage.exists(file_name):
                storage.delete(file_name)
        except Exception as e:
            print(f"Error deleting file {file_name}: {e}")


def _delete_case_study(request, pk=None):
    """Delete a CaseStudy by ID and remove its associated media files after commit."""
    try:
        raw_id = pk if pk is not None else request.query_params.get('id')
        if (raw_id is None or str(raw_id).strip() == '') and isinstance(request.data, dict):
            raw_id = request.data.get('id')

        if raw_id is None or str(raw_id).strip() == '':
            return Response(
                {'success': False, 'error': True, 'statuscode': 400, 'message': 'Case study ID is required.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            case_study_id = int(raw_id)
        except (TypeError, ValueError):
            return Response(
                {'success': False, 'error': True, 'statuscode': 400, 'message': 'Invalid case study ID.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        case_study = (
            models.CaseStudy.objects
            .prefetch_related('solution_steps', 'outcomes')
            .filter(pk=case_study_id)
            .first()
        )
        if not case_study:
            return Response(
                {'success': False, 'error': True, 'statuscode': 404, 'message': 'Case study not found.'},
                status=status.HTTP_404_NOT_FOUND,
            )

        images_to_delete = _collect_case_study_images(case_study)

        with transaction.atomic():
            case_study.delete()
            transaction.on_commit(lambda: _delete_storage_files(images_to_delete))

        return Response(
            {
                'success': True,
                'error': False,
                'statuscode': 200,
                'message': 'Case study deleted successfully.',
            },
            status=status.HTTP_200_OK,
        )
    except Exception as e:
        print(f"Error occurred: {e}")
        return Response(
            {'success': False, 'error': True, 'statuscode': 500, 'message': 'Something went wrong.'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


def _extract_case_study_id(request, pk=None):
    """Extract CaseStudy ID from path, query params, or request body."""
    raw_id = pk if pk is not None else request.query_params.get('id')
    if (raw_id is None or str(raw_id).strip() == '') and isinstance(request.data, dict):
        raw_id = request.data.get('id')

    if raw_id is None or str(raw_id).strip() == '':
        return None, Response(
            {'success': False, 'error': True, 'statuscode': 400, 'message': 'Case study ID is required.'},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        return int(raw_id), None
    except (TypeError, ValueError):
        return None, Response(
            {'success': False, 'error': True, 'statuscode': 400, 'message': 'Invalid case study ID.'},
            status=status.HTTP_400_BAD_REQUEST,
        )


def _update_case_study(request, pk=None, partial=False):
    """Update a CaseStudy by ID with full nested data and clean up replaced/removed images."""
    try:
        case_study_id, error_response = _extract_case_study_id(request, pk=pk)
        if error_response is not None:
            return error_response

        case_study = (
            models.CaseStudy.objects
            .prefetch_related(
                'counters',
                'challenge_points',
                'solution_steps__bullet_points',
                'outcomes',
                'tech_categories',
            )
            .filter(pk=case_study_id)
            .first()
        )
        if not case_study:
            return Response(
                {'success': False, 'error': True, 'statuscode': 404, 'message': 'Case study not found.'},
                status=status.HTTP_404_NOT_FOUND,
            )

        old_images = _collect_case_study_images(case_study)
        data, preserved_step_images, preserved_outcome_images = _parse_case_study_payload(
            request, instance=case_study
        )

        serializer = CaseStudyCreateSerializer(
            instance=case_study,
            data=data,
            partial=partial,
            context={
                'request': request,
                'preserved_step_images': preserved_step_images,
                'preserved_outcome_images': preserved_outcome_images,
            },
        )

        if serializer.is_valid():
            with transaction.atomic():
                updated_case_study = serializer.save()
                refreshed = (
                    models.CaseStudy.objects
                    .prefetch_related(
                        'counters',
                        'challenge_points',
                        'solution_steps__bullet_points',
                        'outcomes',
                        'tech_categories',
                    )
                    .get(pk=updated_case_study.pk)
                )
                new_image_names = {
                    file_name for _, file_name in _collect_case_study_images(refreshed)
                }
                obsolete_images = [
                    (storage, file_name)
                    for storage, file_name in old_images
                    if file_name not in new_image_names
                ]
                if obsolete_images:
                    transaction.on_commit(lambda: _delete_storage_files(obsolete_images))

            return Response(
                {
                    'success': True,
                    'error': False,
                    'statuscode': 200,
                    'message': 'Case study updated successfully.',
                    'data': CaseStudyCreateSerializer(refreshed, context={'request': request}).data,
                },
                status=status.HTTP_200_OK,
            )

        return Response(
            {'success': False, 'error': True, 'statuscode': 400, 'message': 'Validation failed.', 'data': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )
    except ValidationError as e:
        return Response(
            {'success': False, 'error': True, 'statuscode': 400, 'message': 'Validation failed.', 'data': e.detail},
            status=status.HTTP_400_BAD_REQUEST,
        )
    except Exception as e:
        print(f"Error occurred: {e}")
        return Response(
            {'success': False, 'error': True, 'statuscode': 500, 'message': 'Something went wrong.'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


class CaseStudyEditAPIView(APIView):
    """Edit a case study (full or partial) with images and nested sections."""
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def put(self, request, pk=None):
        return _update_case_study(request, pk=pk, partial=False)

    def patch(self, request, pk=None):
        return _update_case_study(request, pk=pk, partial=True)

    def post(self, request, pk=None):
        return _update_case_study(request, pk=pk, partial=True)


class CaseStudyActiveListAPIView(APIView):
    """Fetch all active case studies (status=True) with only id, main_title, and slug without pagination."""

    def get(self, request):
        try:
            case_studies = (
                models.CaseStudy.objects
                .filter(status=True)
                .only('id', 'main_title', 'slug')
                .order_by('-updated_at', '-id')
            )
            serializer = CaseStudyDropdownSerializer(case_studies, many=True)
            return Response(
                {
                    'success': True,
                    'error': False,
                    'statuscode': 200,
                    'message': 'Active case study list fetched successfully.',
                    'data': serializer.data,
                },
                status=status.HTTP_200_OK,
            )
        except Exception as e:
            print(f"Error occurred: {e}")
            return Response(
                {'success': False, 'error': True, 'statuscode': 500, 'message': 'Something went wrong.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class CaseStudyDetailBySlugAPIView(APIView):
    """Fetch full case study details by slug."""

    def get(self, request, slug=None):
        try:
            lookup_slug = (slug if slug is not None else request.query_params.get('slug') or '').strip()
            if not lookup_slug:
                return Response(
                    {'success': False, 'error': True, 'statuscode': 400, 'message': 'Case study slug is required.'},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            case_study = _get_case_study_with_related(slug=lookup_slug)
            if not case_study:
                return Response(
                    {'success': False, 'error': True, 'statuscode': 404, 'message': 'Case study not found.'},
                    status=status.HTTP_404_NOT_FOUND,
                )

            serializer = CaseStudyCreateSerializer(case_study, context={'request': request})
            return Response(
                {
                    'success': True,
                    'error': False,
                    'statuscode': 200,
                    'message': 'Case study details fetched successfully.',
                    'data': serializer.data,
                },
                status=status.HTTP_200_OK,
            )
        except Exception as e:
            print(f"Error occurred: {e}")
            return Response(
                {'success': False, 'error': True, 'statuscode': 500, 'message': 'Something went wrong.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


