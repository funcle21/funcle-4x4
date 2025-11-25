"""
Contact Views
Views for contact form and quote requests
"""

from django.views.generic import FormView
from django.urls import reverse_lazy
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import redirect
from .forms import ContactForm, QuoteRequestForm
from .models import QuoteItem
from apps.products.models import Product


class ContactView(FormView):
    """Contact form view"""
    
    template_name = 'contact/contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('core:home')
    
    def form_valid(self, form):
        """Handle successful form submission"""
        # Save the contact message
        contact_message = form.save()
        
        # Send email notification to admin
        try:
            subject = f"New Contact Message: {contact_message.subject}"
            message = f"""
New contact message received from {contact_message.full_name}

Email: {contact_message.email}
Phone: {contact_message.phone}
Subject: {contact_message.subject}

Message:
{contact_message.message}

---
Sent from Funcle 4x4 Website
            """
            
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [settings.EMAIL_HOST_USER],
                fail_silently=True,
            )
        except Exception as e:
            # Log error but don't fail the form submission
            print(f"Email sending failed: {e}")
        
        # Success message
        messages.success(
            self.request,
            'Thank you for contacting us! We will get back to you as soon as possible.'
        )
        
        return super().form_valid(form)
    
    def form_invalid(self, form):
        """Handle invalid form submission"""
        messages.error(
            self.request,
            'Please correct the errors below and try again.'
        )
        return super().form_invalid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        context['page_title'] = 'Contact Us'
        context['whatsapp_number'] = settings.WHATSAPP_NUMBER
        context['whatsapp_link'] = f"https://wa.me/{settings.WHATSAPP_NUMBER}"
        
        # Business information
        context['business_info'] = {
            'name': 'Funcle 4x4',
            'email': 'info@funcle4x4.com',
            'phone': '+254 712 345 678',
            'address': 'Nairobi, Kenya',
            'hours': 'Mon-Fri: 8:00 AM - 6:00 PM, Sat: 9:00 AM - 4:00 PM'
        }
        
        return context


class QuoteRequestView(FormView):
    """Quote request form view"""
    
    template_name = 'contact/quote_request.html'
    form_class = QuoteRequestForm
    success_url = reverse_lazy('core:home')
    
    def get_initial(self):
        """Pre-fill form with product selections if coming from product page"""
        initial = super().get_initial()
        
        # Get product IDs from query parameters
        product_ids = self.request.GET.getlist('product')
        if product_ids:
            initial['selected_products'] = product_ids
        
        return initial
    
    def form_valid(self, form):
        """Handle successful quote request submission"""
        # Save the quote request
        quote_request = form.save()
        
        # Get selected product IDs from POST data
        product_ids = self.request.POST.getlist('products')
        
        # Create QuoteItem entries
        for product_id in product_ids:
            try:
                product = Product.objects.get(id=product_id, is_active=True)
                quantity = int(self.request.POST.get(f'quantity_{product_id}', 1))
                notes = self.request.POST.get(f'notes_{product_id}', '')
                
                QuoteItem.objects.create(
                    quote_request=quote_request,
                    product=product,
                    quantity=quantity,
                    notes=notes
                )
            except (Product.DoesNotExist, ValueError):
                continue
        
        # Send email notification to admin
        try:
            items_list = "\n".join([
                f"- {item.quantity}x {item.product.name} (SKU: {item.product.sku})"
                + (f"\n  Notes: {item.notes}" if item.notes else "")
                for item in quote_request.quote_items.all()
            ])
            
            subject = f"New Quote Request #{quote_request.id} - {quote_request.full_name}"
            message = f"""
New quote request received!

Customer Information:
Name: {quote_request.full_name}
Email: {quote_request.email}
Phone: {quote_request.phone}
Vehicle: {quote_request.land_cruiser_model}

Requested Items:
{items_list}

Additional Notes:
{quote_request.additional_notes or 'None'}

---
Quote Request ID: #{quote_request.id}
Sent from Funcle 4x4 Website
            """
            
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [settings.EMAIL_HOST_USER],
                fail_silently=True,
            )
        except Exception as e:
            print(f"Email sending failed: {e}")
        
        # Generate WhatsApp message
        whatsapp_message = self.generate_whatsapp_message(quote_request)
        whatsapp_url = f"https://wa.me/{settings.WHATSAPP_NUMBER}?text={whatsapp_message}"
        
        # Success message with WhatsApp option
        messages.success(
            self.request,
            f'Quote request submitted successfully! Request ID: #{quote_request.id}. '
            f'We will contact you shortly with pricing details.'
        )
        
        # Store WhatsApp URL in session for success page
        self.request.session['whatsapp_quote_url'] = whatsapp_url
        
        return super().form_valid(form)
    
    def generate_whatsapp_message(self, quote_request):
        """Generate WhatsApp message for quote request"""
        import urllib.parse
        
        items_text = ", ".join([
            f"{item.quantity}x {item.product.name}"
            for item in quote_request.quote_items.all()
        ])
        
        message = (
            f"Hello! I submitted a quote request (#{quote_request.id}) for my "
            f"{quote_request.land_cruiser_model}. Items: {items_text}. "
            f"Can you provide pricing? - {quote_request.full_name}"
        )
        
        return urllib.parse.quote(message)
    
    def form_invalid(self, form):
        """Handle invalid form submission"""
        messages.error(
            self.request,
            'Please correct the errors below and try again.'
        )
        return super().form_invalid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        context['page_title'] = 'Request a Quote'
        
        # Get pre-selected products from query parameters
        product_ids = self.request.GET.getlist('product')
        if product_ids:
            context['selected_products'] = Product.objects.filter(
                id__in=product_ids,
                is_active=True
            ).select_related('category')
        else:
            context['selected_products'] = []
        
        # Get all products for selection
        context['all_products'] = Product.objects.filter(
            is_active=True
        ).select_related('category').order_by('name')
        
        context['whatsapp_number'] = settings.WHATSAPP_NUMBER
        
        return context
