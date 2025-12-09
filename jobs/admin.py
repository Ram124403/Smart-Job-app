from django.contrib import admin
from django.utils import timezone
from django import forms
from .models import Profile, Job, Application


class JobAdminForm(forms.ModelForm):
    """Custom form for Job with date validation"""
    
    class Meta:
        model = Job
        fields = '__all__'
    
    def clean_last_date(self):
        """Validate last_date field"""
        last_date = self.cleaned_data.get('last_date')
        
        if last_date:
            # Check if year is 2025 or later
            if last_date.year < 2025:
                raise forms.ValidationError(
                    '❌ ERROR: Only dates from 2025 onwards are allowed! '
                    'Please select a date from January 1, 2025 or later.'
                )
            
            # Check if date is not in the past
            if last_date < timezone.now().date():
                raise forms.ValidationError(
                    '❌ ERROR: Last date cannot be in the past. '
                    'Please select a future date from 2025 onwards.'
                )
        
        return last_date


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    form = JobAdminForm
    
    list_display = ('title', 'company', 'location', 'job_type', 'salary', 'last_date', 'posted_at')
    list_filter = ('job_type', 'location', 'posted_at')
    search_fields = ('title', 'company', 'location')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'company', 'location', 'job_type')
        }),
        ('Job Details', {
            'fields': ('description', 'requirements', 'experience_required', 'salary')
        }),
        ('Media', {
            'fields': ('company_logo', 'job_image'),
            'description': 'Upload company logo and job banner images'
        }),
        ('Important Dates', {
            'fields': ('posted_at', 'last_date'),
            'description': '<strong style="color: #d63031;">⚠️ Last Date: Only 2025 onwards allowed!</strong>'
        }),
    )
    
    readonly_fields = ('posted_at',)
    
    def get_form(self, request, obj=None, **kwargs):
        """Set default values for date fields"""
        form = super().get_form(request, obj, **kwargs)
        
        # Set default for last_date to 30 days from today
        if 'last_date' in form.base_fields:
            form.base_fields['last_date'].initial = (timezone.now() + timezone.timedelta(days=30)).date()
            form.base_fields['last_date'].help_text = (
                '<span style="color: #d63031;"><strong>📌 IMPORTANT: Select only dates from 2025 onwards!</strong></span><br>'
                'Default: 30 days from today'
            )
        
        return form
    
    class Media:
        """Add custom JavaScript to fix date picker"""
        js = (
            'admin/js/date_picker_fix.js',
        )
        css = {
            'all': ('admin/css/admin_custom.css',)
        }


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('job', 'full_name', 'email', 'status', 'applied_at')
    list_filter = ('status', 'applied_at')
    search_fields = ('full_name', 'email', 'job__title')
    readonly_fields = ('applied_at',)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'skills')
    search_fields = ('user__username', 'full_name', 'skills')


