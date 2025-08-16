from odoo import http
from odoo.http import request
from odoo.exceptions import ValidationError

class ContactUsController(http.Controller):
    @http.route('/contactus', type='http', auth='public', website=True)
    def contact_us(self, **kwargs):
        return request.render('contactus.contactus_page', {})
    
    @http.route('/contactus/submit', type='http', auth='public', website=True, methods=['POST'], csrf=False)
    def submit_contact(self, **kwargs):
        try:
            # Create contact inquiry record
            inquiry_data = {
                'name': kwargs.get('name', ''),
                'email': kwargs.get('email', ''),
                'phone': kwargs.get('phone', ''),
                'business_field': kwargs.get('business_field', ''),
                'employee_count': kwargs.get('employee_count', ''),
                'goals': kwargs.get('goals', ''),
            }
            
            # Validate required fields
            if not inquiry_data['name'] or not inquiry_data['email']:
                return request.render('contactus.contactus_page', {
                    'error': 'Name and Email are required fields.'
                })
            
            # Create the record
            inquiry = request.env['contact.inquiry'].sudo().create(inquiry_data)
            
            return request.render('contactus.contactus_page', {
                'success': 'Thank you for your inquiry! We will contact you soon.'
            })
            
        except Exception as e:
            return request.render('contactus.contactus_page', {
                'error': f'An error occurred: {str(e)}'
            })
