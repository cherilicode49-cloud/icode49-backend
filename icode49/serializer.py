from rest_framework import serializers
from icode49 import models
from django.conf import settings
from django.db.models import Q
from datetime import datetime



class BlogCategorySerializer(serializers.ModelSerializer):   
    
    class Meta:
        model = models.BlogCategory
        fields = '__all__'


class AdminRightSerializer(serializers.ModelSerializer):   
    module = serializers.ReadOnlyField(source='module.module')
    class Meta:
        model = models.AdminRight
        fields = '__all__'


class AdminUserSerializer(serializers.ModelSerializer):   
    
    class Meta:
        model = models.AdminUser
        fields = '__all__'

class BlogDetailSerializer(serializers.ModelSerializer):   
    category_name = serializers.ReadOnlyField(source='category.category')
    class Meta:
        model = models.BlogDetail
        fields = '__all__'
    
    def to_representation(self, instance):
        self.fields['service'] =  ServiceSerializer(read_only=True, many=True)
        return super(BlogDetailSerializer, self).to_representation(instance)

class BlogListSerializer(serializers.ModelSerializer):   
    category_name = serializers.ReadOnlyField(source='category.category')
    class Meta:
        model = models.BlogDetail
        fields = '__all__'
    
    

class BlogDetailSlugSerializer(serializers.ModelSerializer):   

    class Meta:
        model = models.BlogDetail
        fields = '__all__'

    def to_representation(self, instance):
        self.fields['category'] =  BlogCategorySerializer(read_only=True)
        self.fields['service'] =  ServiceSerializer(read_only=True, many=True)

        return super(BlogDetailSlugSerializer, self).to_representation(instance)


class PortfolioCategorySerializer(serializers.ModelSerializer):   
    
    class Meta:
        model = models.PortfolioCategory
        fields = '__all__'

class TechnologySerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.Technology
        fields = '__all__'

class ServiceSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.Service
        fields = '__all__'


class PortfolioDetailSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.PortfolioDetail
        fields = '__all__'


class PortfolioListSerializer(serializers.ModelSerializer):  
    category_name = serializers.ReadOnlyField(source='category.category')

    class Meta:
        model = models.PortfolioDetail
        fields = '__all__'

    def to_representation(self, instance):
        self.fields['technology'] =  TechnologySerializer(read_only=True, many=True)
        self.fields['service'] =  ServiceSerializer(read_only=True, many=True)
        return super(PortfolioListSerializer, self).to_representation(instance)



class TestimonialDetailSerializer(serializers.ModelSerializer):  
    class Meta:
        model = models.TestimonialDetail
        fields = '__all__'



class ContactUsSerializer(serializers.ModelSerializer):  
    class Meta:
        model = models.ContactUs
        fields = '__all__'



class UAEContactUsSerializer(serializers.ModelSerializer):  
    class Meta:
        model = models.UAEContactUs
        fields = '__all__'


class HiringDepartmentSerializer(serializers.ModelSerializer):  
    class Meta:
        model = models.HiringDepartment
        fields = '__all__'


class HiringDetailSerializer(serializers.ModelSerializer):  
    department_name = serializers.ReadOnlyField(source='department.title')

    class Meta:
        model = models.HiringDetail
        fields = '__all__'


class JobHiringDetailSerializer(serializers.ModelSerializer):  

    class Meta:
        model = models.JobHiringDetail
        fields = '__all__'



class BlogDataSerializer(serializers.ModelSerializer):   

    class Meta:
        model = models.BlogDetail
        fields = ['id', 'title']
    


class FAQDetailSerializer(serializers.ModelSerializer):   

    class Meta:
        model = models.FAQDetail
        fields = '__all__'


class PageLinkOGDataSerializer(serializers.ModelSerializer):   
    page_og_image = serializers.SerializerMethodField()

    class Meta:
        model = models.PageLinkOGData
        fields = '__all__'

    def get_page_og_image(self, obj):
        if obj.page_og_image:
            return f"https://service.icode49.com/media/{obj.page_og_image}"
        return None

class UAEBlogListSerializer(serializers.ModelSerializer):   
    category_name = serializers.ReadOnlyField(source='category.category')
    class Meta:
        model = models.UaeBlogDetail
        fields = '__all__'
    
    
class UaePortfolioDetailSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.UaePortfolioDetail
        fields = '__all__'

    
    def to_representation(self, instance):
        self.fields['category'] =  PortfolioCategorySerializer(read_only=True)
        self.fields['technology'] =  TechnologySerializer(read_only=True, many=True)
        self.fields['service'] =  ServiceSerializer(read_only=True, many=True)
        return super(UaePortfolioDetailSerializer, self).to_representation(instance)


class UaeTestimonialDetailSerializer(serializers.ModelSerializer):  
    class Meta:
        model = models.UaeTestimonialDetail
        fields = '__all__'




class UaePageLinkOGDataSerializer(serializers.ModelSerializer):   
    page_og_image = serializers.SerializerMethodField()

    class Meta:
        model = models.UaePageLinkOGData
        fields = '__all__'

    def get_page_og_image(self, obj):
        if obj.page_og_image:
            return f"https://service.icode49.com/media/{obj.page_og_image}"
        return None