from rest_framework import serializers
from icode49 import models
from django.conf import settings
from django.db.models import Q
from datetime import datetime
import os
from django.db import transaction
from django.utils.text import slugify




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
    case_study_slug = serializers.ReadOnlyField(source='case_study.slug')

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


# =====================================================
# COMMON IMAGE VALIDATION
# =====================================================

class ValidatedImageField(serializers.ImageField):

    allowed_extensions = ['jpg', 'jpeg', 'png', 'webp', 'svg']
    max_size = 5 * 1024 * 1024  # 5 MB

    def to_internal_value(self, data):

        if data and hasattr(data, 'name') and hasattr(data, 'size'):
            extension = os.path.splitext(data.name)[1].lower().lstrip('.')

            if extension not in self.allowed_extensions:
                raise serializers.ValidationError(
                    'Only JPG, JPEG, PNG, WEBP and SVG images are allowed.'
                )

            if data.size > self.max_size:
                raise serializers.ValidationError(
                    'Image size must not exceed 5 MB.'
                )

            if extension == 'svg':
                file_obj = serializers.FileField.to_internal_value(self, data)
                content = file_obj.read()
                file_obj.seek(0)
                if b'<svg' not in content.lower():
                    raise serializers.ValidationError('Upload a valid SVG image.')
                return file_obj

        return super().to_internal_value(data)


# =====================================================
# COUNTER SERIALIZER
# =====================================================

class CaseStudyCounterSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CaseStudyCounter
        fields = ['value', 'label', 'display_order']

    def validate_value(self, value):
        if not value.strip():
            raise serializers.ValidationError('Counter value cannot be empty.')
        return value.strip()

    def validate_label(self, value):
        if not value.strip():
            raise serializers.ValidationError('Counter label cannot be empty.')
        return value.strip()


# =====================================================
# CHALLENGE POINT SERIALIZER
# =====================================================

class CaseStudyChallengePointSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CaseStudyChallengePoint
        fields = ['point_number', 'description', 'display_order']

    def validate_description(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                'Challenge description is required.'
            )
        return value.strip()


# =====================================================
# SOLUTION BULLET SERIALIZER
# =====================================================

class CaseStudySolutionBulletSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CaseStudySolutionBullet
        fields = ['bullet_text']

    def validate_bullet_text(self, value):
        if not value.strip():
            raise serializers.ValidationError('Bullet point cannot be empty.')
        return value.strip()


# =====================================================
# SOLUTION STEP SERIALIZER
# =====================================================

class CaseStudySolutionStepSerializer(serializers.ModelSerializer):
    bullet_points = CaseStudySolutionBulletSerializer(many=True, required=False)
    step_image = ValidatedImageField(required=False, allow_null=True)
    class Meta:
        model = models.CaseStudySolutionStep
        fields = ['step_number', 'nav_label', 'step_badge', 'step_title', 'step_image', 'display_order', 'bullet_points']

    def validate_step_number(self, value):
        if value < 1:
            raise serializers.ValidationError('Step number must be greater than zero.')
        return value

    def validate(self, attrs):

        if not attrs.get('step_title') and not attrs.get('nav_label'):
            raise serializers.ValidationError(
                'Step title or navigation label is required.'
            )

        return attrs


# =====================================================
# OUTCOME SERIALIZER
# =====================================================

class CaseStudyOutcomeSerializer(serializers.ModelSerializer):
    icon_image = ValidatedImageField(required=False, allow_null=True)
    class Meta:
        model = models.CaseStudyOutcome
        fields = ['outcome_title', 'icon_image', 'display_order']

    def validate_outcome_title(self, value):
        if not value.strip():
            raise serializers.ValidationError('Outcome title is required.')
        return value.strip()


# =====================================================
# TECHNOLOGY CATEGORY SERIALIZER
# =====================================================

class CaseStudyTechCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CaseStudyTechCategory
        fields = ['category_name', 'tech_pills', 'display_order']

    def validate_category_name(self, value):
        if not value.strip():
            raise serializers.ValidationError('Technology category name is required.')
        return value.strip()

    def validate_tech_pills(self, value):
        if value:
            pills = [item.strip() for item in value.split(',') if item.strip()]

            if len(pills) != len(set(p.lower() for p in pills)):
                raise serializers.ValidationError('Duplicate technology pills are not allowed.')
            return ', '.join(pills)
        return value


# =====================================================
# MAIN CASE STUDY CREATE SERIALIZER
# =====================================================

class CaseStudyCreateSerializer(serializers.ModelSerializer):
    counters = CaseStudyCounterSerializer(many=True, required=False)
    challenge_points = CaseStudyChallengePointSerializer(many=True, required=False)
    solution_steps = CaseStudySolutionStepSerializer(many=True, required=False)
    outcomes = CaseStudyOutcomeSerializer(many=True, required=False)
    tech_categories = CaseStudyTechCategorySerializer(many=True, required=False)
    og_image = ValidatedImageField(required=False, allow_null=True)
    banner_image = ValidatedImageField(required=False, allow_null=True)
    challenge_card_image = ValidatedImageField(required=False, allow_null=True)
    solution_card_image = ValidatedImageField(required=False, allow_null=True)
    product_illustration_image = ValidatedImageField(required=False, allow_null=True)
    slug = serializers.SlugField(max_length=500, required=True, allow_blank=False, allow_null=False)

    class Meta:
        model = models.CaseStudy
        fields = ['id', 'slug', 'status', 'meta_title', 'meta_description', 'meta_keywords', 'og_title', 'og_description', 'og_image', 'eyebrow_text', 'eyebrow_accent_text',
            'main_title', 'industry_label', 'industry_value', 'cta_button_text', 'cta_button_link', 'banner_image', 'section_eyebrow_text', 'hls_video_url',
            'challenges_tab_label', 'solutions_tab_label', 'outcomes_tab_label', 'tech_stack_tab_label', 'challenge_card_image', 'challenge_label', 'challenge_title',
            'challenge_description', 'solution_card_image', 'solution_label', 'solution_title', 'solution_card_description', 'product_eyebrow_pill', 'product_heading',
            'product_subtitle', 'product_illustration_image', 'challenge_points', 'solution_eyebrow_pill', 'solution_heading', 'solution_description', 'solution_highlighted_text',
            'solution_steps', 'outcome_eyebrow_pill', 'outcome_heading', 'outcomes', 'tech_stack_eyebrow_pill', 'tech_stack_heading', 'tech_categories', 'bottom_cta_eyebrow_text',
            'bottom_cta_eyebrow_accent_text', 'bottom_cta_heading', 'bottom_cta_button_text', 'bottom_cta_button_link', 'counters', 'created_at', 'updated_at']

        read_only_fields = ['id', 'created_at', 'updated_at']

    # -------------------------------------------------
    # SLUG VALIDATION
    # -------------------------------------------------

    def validate_slug(self, value):
        if value:
            value = slugify(value)
            qs = models.CaseStudy.objects.filter(slug=value)
            if self.instance is not None:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError('This slug already exists.')
        return value or None

    # -------------------------------------------------
    # MAIN TITLE VALIDATION
    # -------------------------------------------------

    def validate_main_title(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError('Case study main title is required.')
        return value.strip()

    # -------------------------------------------------
    # VIDEO URL VALIDATION
    # -------------------------------------------------

    def validate_hls_video_url(self, value):
        if value and not value.startswith(('http://', 'https://')):
            raise serializers.ValidationError('Enter a valid HTTP or HTTPS video URL.')
        return value

    # -------------------------------------------------
    # MAIN VALIDATION
    # -------------------------------------------------

    def validate(self, attrs):
        # Require at least one identifier.
        main_title = attrs.get('main_title', getattr(self.instance, 'main_title', None))
        slug = attrs.get('slug', getattr(self.instance, 'slug', None))
        if not main_title and not slug:
            raise serializers.ValidationError({'main_title': 'Main title or slug is required.'})

        # Check duplicate solution step numbers.
        steps = attrs.get('solution_steps', [])
        step_numbers = [step['step_number'] for step in steps]

        if len(step_numbers) != len(set(step_numbers)):
            raise serializers.ValidationError({'solution_steps': 'Duplicate step numbers are not allowed.'})

        # Check duplicate challenge point numbers.
        points = attrs.get('challenge_points', [])
        point_numbers = [point['point_number'] for point in points]

        if len(point_numbers) != len(set(point_numbers)):
            raise serializers.ValidationError({'challenge_points': 'Duplicate challenge point numbers are not allowed.'})

        # Check duplicate technology category names.
        categories = attrs.get('tech_categories', [])
        category_names = [item['category_name'].strip().lower() for item in categories]

        if len(category_names) != len(set(category_names)):
            raise serializers.ValidationError({'tech_categories': 'Duplicate technology categories are not allowed.'})
        return attrs

    # -------------------------------------------------
    # CREATE ALL RECORDS
    # -------------------------------------------------

    @transaction.atomic
    def create(self, validated_data):

        counters_data = validated_data.pop('counters', [])
        challenge_points_data = validated_data.pop('challenge_points', [])
        solution_steps_data = validated_data.pop('solution_steps', [])
        outcomes_data = validated_data.pop('outcomes', [])
        tech_categories_data = validated_data.pop('tech_categories', [])
        case_study = models.CaseStudy.objects.create(**validated_data)
        for counter in counters_data:
            models.CaseStudyCounter.objects.create(case_study=case_study, **counter)

        # Create Challenge Points
        for point in challenge_points_data:
            models.CaseStudyChallengePoint.objects.create(case_study=case_study, **point)

        # Create Solution Steps and Bullet Points
        for step in solution_steps_data:
            bullet_points = step.pop('bullet_points', [])
            solution_step = models.CaseStudySolutionStep.objects.create(case_study=case_study, **step)

            for bullet in bullet_points:
                models.CaseStudySolutionBullet.objects.create(solution_step=solution_step, **bullet)

        # Create Outcomes
        for outcome in outcomes_data:
            models.CaseStudyOutcome.objects.create(case_study=case_study, **outcome)

        # Create Technology Categories
        for category in tech_categories_data:
            models.CaseStudyTechCategory.objects.create(case_study=case_study, **category)

        return case_study

    # -------------------------------------------------
    # UPDATE ALL RECORDS
    # -------------------------------------------------

    @transaction.atomic
    def update(self, instance, validated_data):
        counters_data = validated_data.pop('counters', None)
        challenge_points_data = validated_data.pop('challenge_points', None)
        solution_steps_data = validated_data.pop('solution_steps', None)
        outcomes_data = validated_data.pop('outcomes', None)
        tech_categories_data = validated_data.pop('tech_categories', None)

        preserved_step_images = self.context.get('preserved_step_images', {})
        preserved_outcome_images = self.context.get('preserved_outcome_images', {})

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if counters_data is not None:
            instance.counters.all().delete()
            for counter in counters_data:
                models.CaseStudyCounter.objects.create(case_study=instance, **counter)

        if challenge_points_data is not None:
            instance.challenge_points.all().delete()
            for point in challenge_points_data:
                models.CaseStudyChallengePoint.objects.create(case_study=instance, **point)

        if solution_steps_data is not None:
            instance.solution_steps.all().delete()
            for idx, step in enumerate(solution_steps_data):
                bullet_points = step.pop('bullet_points', [])
                if not step.get('step_image') and idx in preserved_step_images:
                    step['step_image'] = preserved_step_images[idx]
                solution_step = models.CaseStudySolutionStep.objects.create(case_study=instance, **step)

                for bullet in bullet_points:
                    models.CaseStudySolutionBullet.objects.create(solution_step=solution_step, **bullet)

        if outcomes_data is not None:
            instance.outcomes.all().delete()
            for idx, outcome in enumerate(outcomes_data):
                if not outcome.get('icon_image') and idx in preserved_outcome_images:
                    outcome['icon_image'] = preserved_outcome_images[idx]
                models.CaseStudyOutcome.objects.create(case_study=instance, **outcome)

        if tech_categories_data is not None:
            instance.tech_categories.all().delete()
            for category in tech_categories_data:
                models.CaseStudyTechCategory.objects.create(case_study=instance, **category)

        return instance


# =====================================================
# CASE STUDY LIST SERIALIZER
# =====================================================

class CaseStudyListSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CaseStudy
        fields = [
            'id',
            'main_title',
            'slug',
            'industry_value',
            'status',
            'updated_at',
        ]


class CaseStudyDropdownSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CaseStudy
        fields = [
            'id',
            'main_title',
            'slug',
        ]

