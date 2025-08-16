from odoo import models, fields, api
from odoo.exceptions import ValidationError

class ContactInquiry(models.Model):
    _name = 'contact.inquiry'
    _description = 'Contact Inquiry'
    _order = 'create_date desc'

    name = fields.Char(string='Name', required=True)
    email = fields.Char(string='Email', required=True)
    phone = fields.Char(string='Phone Number')
    business_field = fields.Char(string='Business Field')
    employee_count = fields.Char(string='Number of Employees')
    goals = fields.Text(string='Goals to Achieve')
    state = fields.Selection([
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('qualified', 'Qualified'),
        ('closed', 'Closed')
    ], string='Status', default='new', tracking=True)
    
    create_date = fields.Datetime(string='Created Date', readonly=True)
    contact_date = fields.Datetime(string='Contact Date')
    notes = fields.Text(string='Notes')
    
    @api.constrains('email')
    def _check_email(self):
        for record in self:
            if record.email and '@' not in record.email:
                raise ValidationError('Please enter a valid email address.')
    
    def action_contact(self):
        self.write({
            'state': 'contacted',
            'contact_date': fields.Datetime.now()
        })
    
    def action_qualify(self):
        self.write({'state': 'qualified'})
    
    def action_close(self):
        self.write({'state': 'closed'})
