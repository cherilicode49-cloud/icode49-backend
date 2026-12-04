from rest_framework import status
from django.db import models
from django.contrib.auth.models import User
from django.template.defaultfilters import slugify
from datetime import datetime
from icode49 import validators
from django.core.validators import FileExtensionValidator



class Module(models.Model):
    module = models.CharField(max_length=500 ,verbose_name="module", null=True)
    
    def __str__(self):
        return "%s" % self.module


class AdminUser(models.Model):
    firstname = models.CharField(max_length=500 ,verbose_name="firstname", null=True)
    lastname = models.CharField(max_length=500, verbose_name="lastname",  null=True,)
    email = models.CharField(max_length=500, verbose_name="email",  null=True,)
    password = models.CharField(max_length=500, verbose_name="password",  null=True,)
    position = models.CharField(max_length=500, verbose_name="position",  null=True,)
    created_at = models.DateTimeField(auto_now_add=True)
 
    def __str__(self):
        return "%s" % self.email


class AdminRight(models.Model):
    user = models.ForeignKey(AdminUser, verbose_name='AdminUser', null=True, blank=True, on_delete=models.SET_NULL)
    module = models.ForeignKey(Module, verbose_name='BlogCategory', null=True, blank=True, on_delete=models.SET_NULL)
    view = models.CharField(max_length=500 ,verbose_name="view", null=True)
    edit = models.CharField(max_length=500 ,verbose_name="edit", null=True)
    create = models.CharField(max_length=500 ,verbose_name="create", null=True)
    delete = models.CharField(max_length=500 ,verbose_name="delete", null=True)
    created_at = models.DateTimeField(auto_now_add=True)
 
    def __str__(self):
        return "%s" % self.id


# Create your models here.
class ContactUs(models.Model):
    firstname = models.CharField(max_length=500 ,verbose_name="firstname", null=True)
    lastname = models.CharField(max_length=500, verbose_name="lastname",  null=True,)
    mobile_number = models.CharField(max_length=500, verbose_name="mobile_number",  null=True,)
    email = models.CharField(max_length=500, verbose_name="email",  null=True,)
    country_code = models.CharField(max_length=500, verbose_name="country_code",  null=True,)
    ip_address = models.CharField(max_length=500, verbose_name="ip_address",  null=True,)
    message = models.CharField(max_length=1500, verbose_name="message",  null=True,)
    created_at = models.DateTimeField(auto_now_add=True)
 
    def __str__(self):
        return "%s" % str(self.id)+'--email-->'+str(self.email)


class BlogCategory(models.Model):
    category = models.CharField(max_length=500 ,verbose_name="firstname", null=True)

    def __str__(self):
        return "%s" % self.id

class Service(models.Model):
    title = models.CharField(max_length=500 ,verbose_name="title", null=True)
    slug = models.SlugField(max_length=200, verbose_name='Slug', blank=True, null=True)
    
    def __str__(self):
        return "%s" % self.id
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super(Service, self).save(*args, **kwargs)

class BlogDetail(models.Model):
    category = models.ForeignKey(BlogCategory, verbose_name='BlogCategory', null=True, blank=True, on_delete=models.SET_NULL)
    title = models.CharField(max_length=500 ,verbose_name="title", null=True)
    service = models.ManyToManyField(Service, verbose_name='service', blank=True)
    poster = models.FileField(upload_to='image/blogPoster', verbose_name='Image Poster', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    poster_alt = models.CharField(max_length=500 ,verbose_name="poster_alt", null=True)
    image = models.FileField(upload_to='image/blogImage', verbose_name='Image image', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    image_alt = models.CharField(max_length=500 ,verbose_name="image_alt", null=True)
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    author = models.CharField(max_length=500 ,verbose_name="author", null=True)
    publish_date = models.CharField(max_length=500 ,verbose_name="publish_date", null=True)
    read_time = models.CharField(max_length=500 ,verbose_name="read_time", null=True)
    # slug = models.CharField(max_length=500 ,verbose_name="slug", null=True,blank=True, default=None)
    seo_title = models.CharField(max_length=500 ,verbose_name="seo_title", null=True)
    seo_description = models.CharField(max_length=500 ,verbose_name="seo_description", null=True)
    seo_keywords = models.CharField(max_length=500 ,verbose_name="seo_keywords", null=True)
    og_title = models.CharField(max_length=500 ,verbose_name="og_title", null=True)
    og_description = models.CharField(max_length=500 ,verbose_name="og_description", null=True)
    og_image = models.FileField(upload_to='image/blogOGImage', verbose_name='Image image', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    og_type = models.CharField(max_length=500 ,verbose_name="og_type", null=True)
    og_image_alt = models.CharField(max_length=500 ,verbose_name="og_image_alt", null=True)
    status = models.CharField(max_length=500 ,verbose_name="status", null=True)
    slug = models.CharField(max_length=1000,verbose_name='Slug', blank=True, null=True)

    def __str__(self):
        return "%s" % self.id

    # def save(self, *args, **kwargs):
    #     self.slug = slugify(self.title)
    #     super(BlogDetail, self).save(*args, **kwargs)


class FAQDetail(models.Model):
    blog = models.ForeignKey(BlogDetail, null=True, blank=True, on_delete=models.SET_NULL)
    question = models.CharField(max_length=1000 ,verbose_name="question", null=True)
    answer = models.TextField(verbose_name="Description", null=True,blank=True) 
    status = models.CharField(max_length=20 ,verbose_name="question", null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return "%s" % self.id


class PortfolioCategory(models.Model):
    category = models.CharField(max_length=500 ,verbose_name="category", null=True)

    def __str__(self):
        return "%s" % self.id

class Technology(models.Model):
    title = models.CharField(max_length=500 ,verbose_name="title", null=True)
    image = models.FileField(upload_to='image/TechnologyImage', verbose_name='TechnologyImage', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    uae_image = models.FileField(upload_to='image/TechnologyImage/uae', verbose_name='uae_image', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    def __str__(self):
        return "%s" % self.id



class PortfolioDetail(models.Model):
    category = models.ForeignKey(PortfolioCategory, verbose_name='PortfolioCategory', null=True, blank=True, on_delete=models.SET_NULL)
    case_study = models.ForeignKey('CaseStudy', verbose_name='CaseStudy', null=True, blank=True, on_delete=models.SET_NULL, related_name='portfolios')
    title = models.CharField(max_length=500 ,verbose_name="title", null=True)
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    features = models.TextField(verbose_name="features", null=True,blank=True) 
    project_duration = models.CharField(max_length=500 ,verbose_name="project_duration", null=True, blank=True)
    website_link = models.CharField(max_length=500 ,verbose_name="website_link", null=True, blank=True)
    video_link = models.CharField(max_length=1500 ,verbose_name="video", null=True, blank=True)
    ios_link = models.CharField(max_length=1500 ,verbose_name="ios_link", null=True)
    android_link = models.CharField(max_length=1500 ,verbose_name="android_link", null=True)
    image = models.FileField(upload_to='image/ProjectImage', verbose_name='Image Poster', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    mobile_image = models.FileField(upload_to='image/ProjectMobileImage', verbose_name='Mobile Image Poster', null=True, blank=True,
                            validators=[validators.validate_file_extension_image])
    technology = models.ManyToManyField(Technology, verbose_name='technology', blank=True)
    service = models.ManyToManyField(Service, verbose_name='service', blank=True)
    status = models.CharField(max_length=500 ,verbose_name="status", null=True)
    set_sequence = models.IntegerField(verbose_name="set_sequence", null=True)
    is_featured = models.BooleanField(default=False)
    slug = models.SlugField(verbose_name='Slug', blank=True, null=True)

    def __str__(self):
        return "%s" % self.title

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super(PortfolioDetail, self).save(*args, **kwargs)


class TestimonialDetail(models.Model):
    client_name = models.CharField(max_length=500 ,verbose_name="client_name", null=True)
    client_project_name = models.CharField(max_length=500 ,verbose_name="client_project_name", null=True)
    client_project_role = models.CharField(max_length=500 ,verbose_name="client_project_role", null=True, blank=True)
    client_review = models.TextField(verbose_name="client_review", null=True,blank=True) 
    image = models.FileField(upload_to='image/TestimonialImage', verbose_name='Image Poster', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    video_url = models.CharField(max_length=500 ,verbose_name="video_url", null=True, blank=True)
    status = models.CharField(max_length=500 ,verbose_name="status", null=True)
    def __str__(self):
        return "%s" % self.id



class HiringDepartment(models.Model):
    title = models.CharField(max_length=500 ,verbose_name="title", null=True)
    
    def __str__(self):
        return "%s" % self.id
    

class HiringDetail(models.Model):
    position_name = models.CharField(max_length=500 ,verbose_name="position_name", null=True)
    department = models.ForeignKey(HiringDepartment, verbose_name='HiringDepartment', null=True, blank=True, on_delete=models.SET_NULL)
    description = models.TextField(verbose_name="client_review", null=True,blank=True) 
    available_position_count = models.CharField(max_length=500 ,verbose_name="available_position_count", null=True)
    posted_on = models.CharField(max_length=500 ,verbose_name="posted_on", null=True)
    required_experience = models.CharField(max_length=500 ,verbose_name="required_experience", null=True)
    status = models.CharField(max_length=500 ,verbose_name="status", null=True)
    def __str__(self):
        return "%s" % self.id


class JobHiringDetail(models.Model):
    hiring = models.ForeignKey(HiringDetail, verbose_name='HiringDetail', null=True, blank=True, on_delete=models.SET_NULL)
    name = models.CharField(max_length=500 ,verbose_name="position_name", null=True)
    email = models.CharField(max_length=500 ,verbose_name="email", null=True)
    phone_number = models.CharField(max_length=500 ,verbose_name="phone_number", null=True)
    resume = models.FileField(upload_to='hiring/resume', verbose_name='resume', null=True, blank=True,
                        validators=[validators.validate_file_extension_pdf])
    status = models.CharField(max_length=500 ,verbose_name="status", null=True)
    def __str__(self):
        return "%s" % str(self.id)+'--email-->'+str(self.email)

class PageLinkOGData(models.Model):
    page_link = models.CharField(max_length=500 ,verbose_name="page_link", null=True)
    page_title = models.CharField(max_length=500 ,verbose_name="page_title", null=True)
    page_og_description = models.CharField(max_length=500 ,verbose_name="page_og_description", null=True, default=None, blank=True)
    page_seo_description = models.CharField(max_length=500 ,verbose_name="page_seo_description", null=True, default=None, blank=True)
    keywords = models.CharField(max_length=500 ,verbose_name="keywords", null=True)
    page_og_image = models.FileField(upload_to='PageLink/image', verbose_name='page_og_image', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    
    def __str__(self):
        return "%s" % str(self.id) + str(self.page_link)



class UaePageLinkOGData(models.Model):
    page_link = models.CharField(max_length=500 ,verbose_name="page_link", null=True)
    page_title = models.CharField(max_length=500 ,verbose_name="page_title", null=True)
    page_og_description = models.CharField(max_length=500 ,verbose_name="page_og_description", null=True)
    page_seo_description = models.CharField(max_length=500 ,verbose_name="page_seo_description", null=True)
    keywords = models.CharField(max_length=500 ,verbose_name="keywords", null=True)
    page_og_image = models.FileField(upload_to='PageLink/image', verbose_name='page_og_image', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    
    def __str__(self):
        return "%s" % str(self.id) + str(self.page_link)




class UaeBlogDetail(models.Model):
    category = models.ForeignKey(BlogCategory, verbose_name='BlogCategory', null=True, blank=True, on_delete=models.SET_NULL)
    title = models.CharField(max_length=500 ,verbose_name="title", null=True)
    service = models.ManyToManyField(Service, verbose_name='service', blank=True)
    poster = models.FileField(upload_to='image/uaeblogPoster', verbose_name='Image Poster', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    poster_alt = models.CharField(max_length=500 ,verbose_name="poster_alt", null=True)
    image = models.FileField(upload_to='image/uaeblogImage', verbose_name='Image image', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    image_alt = models.CharField(max_length=500 ,verbose_name="image_alt", null=True)
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    author = models.CharField(max_length=500 ,verbose_name="author", null=True)
    publish_date = models.CharField(max_length=500 ,verbose_name="publish_date", null=True)
    read_time = models.CharField(max_length=500 ,verbose_name="read_time", null=True)
    # slug = models.CharField(max_length=500 ,verbose_name="slug", null=True,blank=True, default=None)
    seo_title = models.CharField(max_length=500 ,verbose_name="seo_title", null=True)
    seo_description = models.CharField(max_length=500 ,verbose_name="seo_description", null=True)
    seo_keywords = models.CharField(max_length=500 ,verbose_name="seo_keywords", null=True)
    og_title = models.CharField(max_length=500 ,verbose_name="og_title", null=True)
    og_description = models.CharField(max_length=500 ,verbose_name="og_description", null=True)
    og_image = models.FileField(upload_to='image/uaeblogOGImage', verbose_name='Image image', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    og_type = models.CharField(max_length=500 ,verbose_name="og_type", null=True)
    og_image_alt = models.CharField(max_length=500 ,verbose_name="og_image_alt", null=True)
    status = models.CharField(max_length=500 ,verbose_name="status", null=True)
    slug = models.CharField(max_length=1000,verbose_name='Slug', blank=True, null=True)

    def __str__(self):
        return "%s" % self.id

    # def save(self, *args, **kwargs):
    #     self.slug = slugify(self.title)
    #     super(UaeBlogDetail, self).save(*args, **kwargs)



class UaePortfolioDetail(models.Model):
    category = models.ForeignKey(PortfolioCategory, verbose_name='PortfolioCategory', null=True, blank=True, on_delete=models.SET_NULL)
    title = models.CharField(max_length=500 ,verbose_name="title", null=True)
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    project_duration = models.CharField(max_length=500 ,verbose_name="project_duration", null=True)
    website_link = models.CharField(max_length=500 ,verbose_name="website_link", null=True)
    video_link = models.CharField(max_length=1500 ,verbose_name="video", null=True)
    ios_link = models.CharField(max_length=1500 ,verbose_name="ios_link", null=True)
    android_link = models.CharField(max_length=1500 ,verbose_name="android_link", null=True)
    image = models.FileField(upload_to='image/uaeProjectImage', verbose_name='Image Poster', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    technology = models.ManyToManyField(Technology, verbose_name='technology', blank=True)
    service = models.ManyToManyField(Service, verbose_name='service', blank=True)
    status = models.CharField(max_length=500 ,verbose_name="status", null=True)
    set_sequence = models.IntegerField(verbose_name="set_sequence", null=True)
    slug = models.SlugField(verbose_name='Slug', blank=True, null=True)

    def __str__(self):
        return "%s" % self.title

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super(UaePortfolioDetail, self).save(*args, **kwargs)

class UaeTestimonialDetail(models.Model):
    client_name = models.CharField(max_length=500 ,verbose_name="client_name", null=True)
    client_project_name = models.CharField(max_length=500 ,verbose_name="client_project_name", null=True)
    client_project_role = models.CharField(max_length=500 ,verbose_name="client_project_role", null=True, blank=True)
    client_review = models.TextField(verbose_name="client_review", null=True,blank=True) 
    image = models.FileField(upload_to='image/uaeTestimonialImage', verbose_name='Image Poster', null=True, blank=True,
                        validators=[validators.validate_file_extension_image])
    video_url = models.CharField(max_length=500 ,verbose_name="video_url", null=True, blank=True)
    status = models.CharField(max_length=500 ,verbose_name="status", null=True)
    def __str__(self):
        return "%s" % self.id


class UAEContactUs(models.Model):
    firstname = models.CharField(max_length=500 ,verbose_name="firstname", null=True)
    lastname = models.CharField(max_length=500, verbose_name="lastname",  null=True,)
    country_code = models.CharField(max_length=500, verbose_name="country_code",  null=True,)
    mobile_number = models.CharField(max_length=500, verbose_name="mobile_number",  null=True,)
    email = models.CharField(max_length=500, verbose_name="email",  null=True,)
    ip_address = models.CharField(max_length=500, verbose_name="ip_address",  null=True,)
    message = models.CharField(max_length=1500, verbose_name="message",  null=True,)
    created_at = models.DateTimeField(auto_now_add=True)
 
    def __str__(self):
        return "%s" % str(self.id)+'--email-->'+str(self.email)

# =====================================================
# IMAGE VALIDATOR
# =====================================================

IMAGE_VALIDATOR = FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'webp', 'svg'])
class CaseStudy(models.Model):

    # -------------------------------------------------
    # General
    # -------------------------------------------------
    slug = models.SlugField(max_length=500, unique=True, blank=True, null=True)
    status = models.BooleanField(default=False)

    # -------------------------------------------------
    # SEO
    # -------------------------------------------------
    meta_title = models.CharField(max_length=500, null=True, blank=True)
    meta_description = models.CharField(max_length=500, null=True, blank=True)
    meta_keywords = models.TextField(null=True, blank=True)
    og_title = models.CharField(max_length=500, null=True, blank=True)
    og_description = models.CharField(max_length=500, null=True, blank=True)
    og_image = models.ImageField(upload_to='image/caseStudy/og/', validators=[IMAGE_VALIDATOR], null=True, blank=True)

    # -------------------------------------------------
    # SECTION 1 - BANNER
    # -------------------------------------------------

    eyebrow_text = models.CharField(max_length=500, null=True, blank=True)
    eyebrow_accent_text = models.CharField(max_length=500, null=True, blank=True)
    main_title = models.CharField(max_length=500, null=True, blank=True)
    industry_label = models.CharField(max_length=500, null=True, blank=True)
    industry_value = models.CharField(max_length=500, null=True, blank=True)
    cta_button_text = models.CharField(max_length=500, null=True, blank=True)
    cta_button_link = models.CharField(max_length=500, null=True, blank=True)
    banner_image = models.ImageField(upload_to='image/caseStudy/banner/', validators=[IMAGE_VALIDATOR], null=True, blank=True)

    # -------------------------------------------------
    # SECTION 2 - TEAM & WORKLOAD COUNTERS
    # -------------------------------------------------

    section_eyebrow_text = models.CharField(max_length=500, null=True, blank=True)

    # -------------------------------------------------
    # SECTION 3 - PRODUCT VIDEO
    # -------------------------------------------------

    hls_video_url = models.URLField(max_length=1000, null=True, blank=True)

    # -------------------------------------------------
    # SECTION 4 - STICKY NAVIGATION TABS
    # -------------------------------------------------

    challenges_tab_label = models.CharField(max_length=500, null=True, blank=True)
    solutions_tab_label = models.CharField(max_length=500, null=True, blank=True)
    outcomes_tab_label = models.CharField(max_length=500, null=True, blank=True)
    tech_stack_tab_label = models.CharField(max_length=500, null=True, blank=True)

    # -------------------------------------------------
    # SECTION 5 - CHALLENGE & SOLUTION INTRO CARDS
    # -------------------------------------------------

    # Card 1 - Challenge

    challenge_card_image = models.ImageField(upload_to='image/caseStudy/challenge_card/', validators=[IMAGE_VALIDATOR], null=True, blank=True)
    challenge_label = models.CharField(max_length=500, null=True, blank=True)
    challenge_title = models.CharField(max_length=500, null=True, blank=True)
    challenge_description = models.TextField(null=True, blank=True)

    # Card 2 - Solution

    solution_card_image = models.ImageField(upload_to='image/caseStudy/solution_card/', validators=[IMAGE_VALIDATOR], null=True, blank=True)
    solution_label = models.CharField(max_length=500, null=True, blank=True)
    solution_title = models.CharField(max_length=500, null=True, blank=True)
    solution_card_description = models.TextField(null=True, blank=True)

    # -------------------------------------------------
    # SECTION 6 - PRODUCT CHALLENGES
    # -------------------------------------------------

    product_eyebrow_pill = models.CharField(max_length=500, null=True, blank=True)
    product_heading = models.CharField(max_length=500, null=True, blank=True)
    product_subtitle = models.TextField(null=True, blank=True)
    product_illustration_image = models.ImageField(upload_to='image/caseStudy/product_illustration/', validators=[IMAGE_VALIDATOR], null=True, blank=True)

    # -------------------------------------------------
    # SECTION 7 - SOLUTION WE PROVIDED
    # -------------------------------------------------

    solution_eyebrow_pill = models.CharField(max_length=500, null=True, blank=True)
    solution_heading = models.CharField(max_length=500, null=True, blank=True)
    solution_description = models.TextField(null=True, blank=True)
    solution_highlighted_text = models.CharField(max_length=500, null=True, blank=True)

    # -------------------------------------------------
    # SECTION 8 - RESULTS & OUTCOMES
    # -------------------------------------------------

    outcome_eyebrow_pill = models.CharField(max_length=500, null=True, blank=True)
    outcome_heading = models.CharField(max_length=500, null=True, blank=True)

    # -------------------------------------------------
    # SECTION 9 - TECHNOLOGY STACK
    # -------------------------------------------------

    tech_stack_eyebrow_pill = models.CharField(max_length=500, null=True, blank=True)
    tech_stack_heading = models.CharField(max_length=500, null=True, blank=True)

    # -------------------------------------------------
    # SECTION 10 - BOTTOM CTA
    # -------------------------------------------------

    bottom_cta_eyebrow_text = models.CharField(max_length=500, null=True, blank=True)
    bottom_cta_eyebrow_accent_text = models.CharField(max_length=500, null=True, blank=True)
    bottom_cta_heading = models.CharField(max_length=500, null=True, blank=True)
    bottom_cta_button_text = models.CharField(max_length=500, null=True, blank=True)
    bottom_cta_button_link = models.CharField(max_length=500, null=True, blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'case_study'
        ordering = ['-id']

    def save(self, *args, **kwargs):

        if not self.slug and self.main_title:

            base_slug = slugify(self.main_title)
            slug = base_slug
            counter = 1

            while CaseStudy.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base_slug}-{counter}'
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.main_title or self.slug or f'Case Study {self.pk}'


# =====================================================
# SECTION 2 - TEAM & WORKLOAD COUNTERS
# =====================================================

class CaseStudyCounter(models.Model):
    case_study = models.ForeignKey(CaseStudy, on_delete=models.CASCADE, related_name='counters')
    value = models.CharField(max_length=100)
    label = models.CharField(max_length=500)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'case_study_counter'
        ordering = ['display_order', 'id']

    def __str__(self):
        return f'{self.value} - {self.label}'


# =====================================================
# SECTION 6 - PRODUCT CHALLENGE POINTS
# =====================================================

class CaseStudyChallengePoint(models.Model):
    case_study = models.ForeignKey(CaseStudy, on_delete=models.CASCADE, related_name='challenge_points')
    point_number = models.PositiveIntegerField(default=1)
    description = models.TextField()
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'case_study_challenge_point'
        ordering = ['display_order', 'id']

    def __str__(self):
        return f'Challenge Point {self.point_number}'


# =====================================================
# SECTION 7 - SOLUTION STEPS
# =====================================================

class CaseStudySolutionStep(models.Model):
    case_study = models.ForeignKey(CaseStudy, on_delete=models.CASCADE, related_name='solution_steps')
    step_number = models.PositiveIntegerField(default=1)
    nav_label = models.CharField(max_length=500, null=True, blank=True)
    step_badge = models.CharField(max_length=500, null=True, blank=True)
    step_title = models.CharField(max_length=500, null=True, blank=True)
    step_image = models.ImageField(upload_to='image/caseStudy/solution_steps/', validators=[IMAGE_VALIDATOR], null=True, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'case_study_solution_step'
        ordering = ['display_order', 'id']

    def __str__(self):
        return f'Step {self.step_number} - {self.step_title or ""}'


# =====================================================
# SECTION 7 - SOLUTION STEP - BULLET POINTS
# =====================================================

class CaseStudySolutionBullet(models.Model):
    solution_step = models.ForeignKey(CaseStudySolutionStep, on_delete=models.CASCADE, related_name='bullet_points')
    bullet_text = models.TextField()

    class Meta:
        db_table = 'case_study_solution_bullet'
        ordering = ['id']

    def __str__(self):
        return self.bullet_text[:100]


# =====================================================
# SECTION 8 - RESULTS & OUTCOMES
# =====================================================

class CaseStudyOutcome(models.Model):
    case_study = models.ForeignKey(CaseStudy, on_delete=models.CASCADE, related_name='outcomes')
    outcome_title = models.CharField(max_length=500)
    icon_image = models.ImageField(upload_to='image/caseStudy/outcomes/', validators=[IMAGE_VALIDATOR], null=True, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'case_study_outcome'
        ordering = ['display_order', 'id']

    def __str__(self):
        return self.outcome_title


# =====================================================
# SECTION 9 - TECHNOLOGY CATEGORIES
# =====================================================

class CaseStudyTechCategory(models.Model):
    case_study = models.ForeignKey(CaseStudy, on_delete=models.CASCADE, related_name='tech_categories')
    category_name = models.CharField(max_length=500)
    tech_pills = models.TextField(null=True, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'case_study_tech_category'
        ordering = ['display_order', 'id']

    def __str__(self):
        return self.category_name
