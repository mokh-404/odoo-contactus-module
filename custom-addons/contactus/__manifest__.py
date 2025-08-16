{
    'name': 'Contact Us Page',
    'version': '1.0',
    'category': 'Website',
    'summary': 'A custom contact us page with form submission handling.',
    'description': """
        This module adds a custom, responsive contact us page to the website.
        Features include:
        - Beautiful bilingual design (Arabic/English)
        - Contact form with business inquiry fields
        - Form submission handling and storage
        - Responsive design for all devices
        - Contact information display
        - Admin interface for managing inquiries
    """,
    'author': 'Your Name',
    'depends': ['base', 'web'],
    'data': [
        'views/contactus_template.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'sequence': 1,
}
