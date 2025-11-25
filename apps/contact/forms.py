"""
Contact Forms
Forms for contact messages and quote requests
"""

from django import forms
from django.core.validators import RegexValidator
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Field, HTML
from .models import ContactMessage, QuoteRequest, QuoteItem


class ContactForm(forms.ModelForm):
    """Contact form for general inquiries"""
    
    # Phone validator for Kenyan format
    phone_validator = RegexValidator(
        regex=r'^(?:\+254|0)[17]\d{8}$',
        message="Enter a valid Kenyan phone number (e.g., 0712345678 or +254712345678)"
    )
    
    full_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Your Full Name',
            'class': 'form-control'
        })
    )
    
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'placeholder': 'your.email@example.com',
            'class': 'form-control'
        })
    )
    
    phone = forms.CharField(
        max_length=20,
        validators=[phone_validator],
        widget=forms.TextInput(attrs={
            'placeholder': '0712345678',
            'class': 'form-control'
        })
    )
    
    subject = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'placeholder': 'Subject of your message',
            'class': 'form-control'
        })
    )
    
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'placeholder': 'Tell us how we can help...',
            'class': 'form-control',
            'rows': 5
        })
    )
    
    class Meta:
        model = ContactMessage
        fields = ['full_name', 'email', 'phone', 'subject', 'message']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Row(
                Column('full_name', css_class='form-group col-md-6 mb-3'),
                Column('email', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Row(
                Column('phone', css_class='form-group col-md-6 mb-3'),
                Column('subject', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Field('message', css_class='form-group mb-3'),
            Submit('submit', 'Send Message', css_class='btn btn-primary btn-lg')
        )
    
    def clean_email(self):
        """Validate email domain"""
        email = self.cleaned_data.get('email')
        if email:
            domain = email.split('@')[-1]
            # Optional: Add domain validation or spam filtering
            return email.lower()
        return email
    
    def clean_phone(self):
        """Normalize phone number format"""
        phone = self.cleaned_data.get('phone')
        if phone:
            # Remove spaces and dashes
            phone = phone.replace(' ', '').replace('-', '')
            # Normalize to +254 format
            if phone.startswith('0'):
                phone = '+254' + phone[1:]
            elif not phone.startswith('+'):
                phone = '+254' + phone
            return phone
        return phone


class QuoteRequestForm(forms.ModelForm):
    """Quote request form for parts inquiry"""
    
    # Phone validator for Kenyan format
    phone_validator = RegexValidator(
        regex=r'^(?:\+254|0)[17]\d{8}$',
        message="Enter a valid Kenyan phone number (e.g., 0712345678 or +254712345678)"
    )
    
    full_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Your Full Name',
            'class': 'form-control'
        })
    )
    
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'placeholder': 'your.email@example.com',
            'class': 'form-control'
        })
    )
    
    phone = forms.CharField(
        max_length=20,
        validators=[phone_validator],
        widget=forms.TextInput(attrs={
            'placeholder': '0712345678',
            'class': 'form-control'
        })
    )
    
    additional_notes = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'placeholder': 'Any additional information (e.g., preferred condition, urgency, installation needs)...',
            'class': 'form-control',
            'rows': 4
        })
    )
    
    class Meta:
        model = QuoteRequest
        fields = ['full_name', 'email', 'phone', 'land_cruiser_model', 'additional_notes']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            HTML('<h5 class="mb-3">Your Information</h5>'),
            Row(
                Column('full_name', css_class='form-group col-md-6 mb-3'),
                Column('email', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Row(
                Column('phone', css_class='form-group col-md-6 mb-3'),
                Column('land_cruiser_model', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            HTML('<h5 class="mt-4 mb-3">Additional Details</h5>'),
            Field('additional_notes', css_class='form-group mb-3'),
            HTML('<div id="selected-products-container"></div>'),
            Submit('submit', 'Submit Quote Request', css_class='btn btn-primary btn-lg')
        )
        
        # Customize land_cruiser_model field
        self.fields['land_cruiser_model'].widget.attrs.update({
            'class': 'form-control'
        })
        self.fields['land_cruiser_model'].label = 'Your Land Cruiser Model'
    
    def clean_email(self):
        """Validate and normalize email"""
        email = self.cleaned_data.get('email')
        if email:
            return email.lower()
        return email
    
    def clean_phone(self):
        """Normalize phone number format"""
        phone = self.cleaned_data.get('phone')
        if phone:
            # Remove spaces and dashes
            phone = phone.replace(' ', '').replace('-', '')
            # Normalize to +254 format
            if phone.startswith('0'):
                phone = '+254' + phone[1:]
            elif not phone.startswith('+'):
                phone = '+254' + phone
            return phone
        return phone
