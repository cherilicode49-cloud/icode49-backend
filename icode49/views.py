
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
import io
from rest_framework.parsers import JSONParser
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
    UaeTestimonialDetailSerializer, UAEContactUsSerializer, UaePageLinkOGDataSerializer

import json
from django.db.models import Q
from django.core.mail.backends.smtp import EmailBackend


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
        get_all_contact = models.ContactUs.objects.all()
        serialiser = ContactUsSerializer(get_all_contact, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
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
        get_all_blog = models.BlogDetail.objects.all()
        serialiser = BlogListSerializer(get_all_blog, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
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

@csrf_exempt
def portfolio_create(request):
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
        features = python_data.get('features')
        

        image = python_data.get('image')
        mobile_image = python_data.get('mobile_image')
        
        technology = python_data.get('technology')
        service = python_data.get('service')

        if technology not in [None,"","null"]:
            try:
                technology = [int(x) for x in technology.split(',')]
            except Exception as e:

                technology = json.loads(technology)
 
        if service not in [None,"","null"]:
            try:
                service = [int(x) for x in service.split(',')]
            except Exception as e:

                service = json.loads(service)
        
        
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
        technology = python_data.get('technology')
        service = python_data.get('service')
        set_sequence = python_data.get('set_sequence')

        if technology not in [None,"","null"]:
            try:
                technology = [int(x) for x in technology.split(',')]
            except Exception as e:

                technology = json.loads(technology)


        if service not in [None,"","null"]:
            try:
                service = [int(x) for x in service.split(',')]
            except Exception as e:

                service = json.loads(service)
                


        check_id = models.PortfolioDetail.objects.filter(id = id).count()
        if check_id == 1:
            before_sequence = models.PortfolioDetail.objects.filter(id = id).values_list('set_sequence', flat=True)[0]

            update = models.PortfolioDetail.objects.get(id = id)
            update.category_id = python_data.get('category', update.category)
            update.title = python_data.get('title', update.title)
            update.description = python_data.get('description', update.description)
            update.features = python_data.get('features', update.features)
            
            update.project_duration = python_data.get('project_duration', update.project_duration)
            update.website_link = python_data.get('website_link', update.website_link)
            update.video_link = python_data.get('video_link', update.video_link)
            update.ios_link = python_data.get('ios_link', update.ios_link)
            update.android_link = python_data.get('android_link', update.android_link)
            update.set_sequence = python_data.get('set_sequence', update.set_sequence)
            update.is_featured = python_data.get('is_featured', update.is_featured)
            
            if type(python_data.get('image')) != str:
                update.image = python_data.get('image', update.image)
                
            if type(python_data.get('mobile_image')) != str:
                update.mobile_image = python_data.get('mobile_image', update.mobile_image)
                        
            update.status = python_data.get('status', update.status)
            update.save()
            update.technology.set(technology)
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
        all_portfolio = models.PortfolioDetail.objects.all().order_by('-id')
        serialiser = PortfolioDetailSerializer(all_portfolio, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def portfolio_list_web(request, slug):
    if request.method == 'POST':
        check_slug = models.Service.objects.filter(slug = slug).count()
        if check_slug == 1:
            all_portfolio = models.PortfolioDetail.objects.filter(service__slug = slug, status = 'Active').order_by('-id')[:3]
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
        check_category = models.PortfolioCategory.objects.filter(id = category).count()
        if check_category == 1:

            all_portfolio = models.PortfolioDetail.objects.filter(category = category, is_featured = False).order_by('-id')
            serialiser = PortfolioListSerializer(all_portfolio, many=True)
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
                'message': "Enter valid category ID."   
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def blog_list(request):
    if request.method == 'POST':
        get_all_blog = models.BlogDetail.objects.filter(status='Active').order_by('-id')
        serialiser = BlogDetailSerializer(get_all_blog, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def portfolio_list(request):
    if request.method == 'POST':
        all_portfolio = models.PortfolioDetail.objects.filter(status = 'Active', is_featured = False).order_by('set_sequence')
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
def featured_portfolio_list(request):
    if request.method == 'POST':
        all_portfolio = models.PortfolioDetail.objects.filter(status = 'Active', is_featured = True).order_by('set_sequence')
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
        faq_list = models.FAQDetail.objects.all().order_by('-id')
        serialiser = FAQDetailSerializer(faq_list, many=True)
        res = {
            'statuscode' : 200,
            "status":"true",
            'data': serialiser.data   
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
        technology = python_data.get('technology')
        service = python_data.get('service')

        if technology not in [None,"","null"]:
            try:
                technology = [int(x) for x in technology.split(',')]
            except Exception as e:

                technology = json.loads(technology)
 
        if service not in [None,"","null"]:
            try:
                service = [int(x) for x in service.split(',')]
            except Exception as e:

                service = json.loads(service)
        
        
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
        technology = python_data.get('technology')
        service = python_data.get('service')
        set_sequence = python_data.get('set_sequence')

        if technology not in [None,"","null"]:
            try:
                technology = [int(x) for x in technology.split(',')]
            except Exception as e:

                technology = json.loads(technology)


        if service not in [None,"","null"]:
            try:
                service = [int(x) for x in service.split(',')]
            except Exception as e:

                service = json.loads(service)
                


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
            update.technology.set(technology)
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