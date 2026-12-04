from django.urls import path
from icode49 import views 
from django.conf.urls.static import static
from django.conf import settings



urlpatterns = [
    path('api/admin_login/',views.admin_login, name='admin_login'),
    
    ## Blog Category
    path('api/blog_category_create/',views.blog_category_create, name='blog_category_create'),
    path('api/all_blog_category/',views.all_blog_category, name='all_blog_category'),
    
    ## PortFolio Category
    path('api/portfolio_category_create/',views.portfolio_category_create, name='portfolio_category_create'),
    path('api/all_portfolio_category/',views.all_portfolio_category, name='all_portfolio_category'),
    
    ## Blog
    path('api/blog_create/',views.blog_create, name='blog_create'),
    path('api/all_blog_list/',views.all_blog_list, name='all_blog_list'),
    path('api/blog_update/',views.blog_update, name='blog_update'),
    path('api/blog_list/',views.blog_list, name='blog_list'),
    path('api/blog_list/<slug:slug>/',views.blog_list_web, name='blog_list_web'),

    path('api/blog_details/<slug:slug>/',views.blog_details, name='blog_details'),
    path('api/blog_preview/<slug:slug>/',views.blog_preview, name='blog_preview'),
    path('api/active_blog_list/',views.active_blog_list, name='active_blog_list'),
    path('api/blog_detail_admin/',views.blog_detail_admin, name='blog_detail_admin'),
    
    ## Technology
    path('api/technology_create/',views.technology_create, name='technology_create'),
    path('api/all_technology/',views.all_technology, name='all_technology'),
    
    ## PortFolio Service
    path('api/portfolio_service_create/',views.portfolio_service_create, name='portfolio_service_create'),
    path('api/all_portfolio_service/',views.all_portfolio_service, name='all_portfolio_service'),
    
    ## PortFolio
    path('api/portfolio_create/',views.portfolio_create, name='portfolio_create'),
    path('api/portfolio_update/',views.portfolio_update, name='portfolio_update'),
    path('api/all_portfolio_list/',views.all_portfolio_list, name='all_portfolio_list'),
    path('api/portfolio_list/',views.portfolio_list, name='portfolio_list'),
    path('api/portfolio_list/<slug:slug>/',views.portfolio_list_web, name='portfolio_list_web'),
    path('api/portfolio_list_by_category/',views.portfolio_list_by_category, name='portfolio_list_by_category'),
    path('api/featured_portfolio_list/',views.featured_portfolio_list, name='featured_portfolio_list'),
    
    ## Testimonial
    path('api/testimonial_create/',views.testimonial_create, name='testimonial_create'),
    path('api/testimonial_update/',views.testimonial_update, name='testimonial_update'),
    path('api/all_testimonial_list/',views.all_testimonial_list, name='all_testimonial_list'),
    path('api/testimonial_list/',views.testimonial_list, name='testimonial_list'),

    ### Contact us
    path('api/contact_us_form/',views.contact_us_form, name='contact_us_form'),
    path('api/all_contact_us_data/',views.all_contact_us_data, name='all_contact_us_data'),
    
    ### Department
    path('api/department_create/',views.department_create, name='department_create'),
    path('api/all_department_list/',views.all_department_list, name='all_department_list'),
    
    ### Hiring
    path('api/hiring_create/',views.hiring_create, name='hiring_create'),
    path('api/hiring_update/',views.hiring_update, name='hiring_update'),
    path('api/all_hiring_list/',views.all_hiring_list, name='all_hiring_list'),
    path('api/active_hiring_list/',views.active_hiring_list, name='active_hiring_list'),
    path('api/department_wise_hiring_list/',views.department_wise_hiring_list, name='department_wise_hiring_list'),
    
    ### job Hiring 
    path('api/apply_for_hiring/',views.apply_for_hiring, name='apply_for_hiring'),
    path('api/apply_for_hiring_list/',views.apply_for_hiring_list, name='apply_for_hiring_list'),

    path('api/mail_send/',views.mail_send, name='mail_send'),
    path('api/mail_send_test/',views.mail_send_test, name='mail_send_test'),


    path('api/site_share/',views.site_share, name='site_share'),

    ### FAQ
    path('api/faq_create/',views.faq_create, name='faq_create'),
    path('api/all_faq_list/',views.all_faq_list, name='all_faq_list'),
    path('api/faq_update/',views.faq_update, name='faq_update'),

    ### page OG image 
    path('api/page_link_data/',views.page_link_data, name='page_link_data'),
    path('api/page_link_data_uae/',views.page_link_data_uae, name='page_link_data_uae'),


    ### uae Blog
    path('api/uae_blog_create/',views.uae_blog_create, name='uae_blog_create'),
    path('api/uae_blog_update/',views.uae_blog_update, name='uae_blog_update'),
    path('api/uae_blog_list/',views.uae_blog_list, name='uae_blog_list'),
    path('api/uae_blog_detail/<slug:slug>/',views.uae_blog_detail, name='uae_blog_detail'),
    path('api/uae_blog_list/<slug:slug>/',views.uae_blog_list_web, name='uae_blog_list_web'),
    

    ## UAE Portfolio
    path('api/uae_portfolio_create/',views.uae_portfolio_create, name='uae_portfolio_create'),
    path('api/uae_portfolio_update/',views.uae_portfolio_update, name='uae_portfolio_update'),
    path('api/uae_portfolio_list/',views.uae_portfolio_list, name='uae_portfolio_list'),
    path('api/uae_portfolio_list/<slug:slug>/',views.uae_portfolio_list_web, name='uae_portfolio_list_web'),

    ### UAE Testimonial
    path('api/uae_testimonial_create/',views.uae_testimonial_create, name='uae_testimonial_create'),
    path('api/uae_testimonial_update/',views.uae_testimonial_update, name='uae_testimonial_update'),
    path('api/uae_testimonial_list/',views.uae_testimonial_list, name='uae_testimonial_list'),
    path('api/all_uae_testimonial_list/',views.all_uae_testimonial_list, name='all_uae_testimonial_list'),

    ### UAE contact us
    path('api/uae_contact_us_form/',views.uae_contact_us_form, name='uae_contact_us_form'),
    path('api/all_uae_contact_us_data/',views.all_uae_contact_us_data, name='all_uae_contact_us_data'),

    ###Case Study
    path('api/case-study/create/', views.CaseStudyCreateAPIView.as_view(), name='case-study-create'),
    path('api/case-study/edit/', views.CaseStudyEditAPIView.as_view(), name='case-study-edit'),
    path('api/case-study/edit/<int:pk>/', views.CaseStudyEditAPIView.as_view(), name='case-study-edit-by-id'),
    path('api/case-study/dropdown-list/', views.CaseStudyActiveListAPIView.as_view(), name='case-study-dropdown-list'),
    path('api/case-study/detail/<slug:slug>/', views.CaseStudyDetailBySlugAPIView.as_view(), name='case-study-detail-by-slug'),
    path('api/case-study/', views.CaseStudyAPIView.as_view(), name='case-study-list-detail'),
    path('api/case-study/<int:pk>/', views.CaseStudyAPIView.as_view(), name='case-study-detail'),


]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
if not settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
