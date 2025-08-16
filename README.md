# Odoo Contact Us Module

This project contains a custom Odoo module that adds a beautiful, responsive "Contact Us" page to your Odoo website.

## Project Structure

```
odoo/
├── custom-addons/           # Odoo custom modules
│   └── contactus/          # Contact Us module
├── Contact us/              # Original static HTML files
├── docker-compose.yml       # Docker configuration
├── Dockerfile               # Custom Odoo image (optional)
├── odoo.conf               # Odoo configuration
└── README.md               # This file
```

## What's Already Done ✅

1. **Odoo Module**: Complete `contactus` module with:
   - Controller for web routing (`/contactus`)
   - QWeb template with responsive design
   - CSS styling with Arabic/English support
   - Static assets (images, CSS)

2. **Features**:
   - Bilingual support (Arabic/English)
   - Responsive design for all devices
   - Contact form with business fields
   - Company information display
   - Modern UI with proper typography

## Setup Instructions

### Option 1: Using Docker (Recommended)

1. **Start the services**:
   ```bash
   docker-compose up -d
   ```

2. **Access Odoo**:
   - Open browser: `http://localhost:8069`
   - Create a new database or use existing one

3. **Install the module**:
   - Go to Apps menu
   - Search for "Contact Us Page"
   - Click Install

4. **Access the page**:
   - Visit: `http://localhost:8069/contactus`

### Option 2: Manual Installation

1. **Copy module to Odoo addons path**:
   ```bash
   cp -r custom-addons/contactus /path/to/odoo/addons/
   ```

2. **Restart Odoo service**

3. **Install module from Apps menu**

## Module Details

### Routes
- **URL**: `/contactus`
- **Controller**: `ContactUsController.contact_us()`
- **Template**: `contactus.contactus_page`

### Dependencies
- `website` module (for website functionality)

### Assets
- CSS: `/contactus/static/src/css/styles.css`
- Images: `/contactus/static/src/img/`

## Customization

### Adding Form Functionality
The current form is static. To make it functional:

1. **Create a model** in `models/` folder
2. **Add form handling** in the controller
3. **Update template** to use Odoo form widgets

### Styling Changes
- Edit `custom-addons/contactus/static/src/css/styles.css`
- Refresh browser to see changes

### Content Updates
- Edit `custom-addons/contactus/views/contactus_template.xml`
- Restart Odoo or update module

## Troubleshooting

### Module Not Visible
- Check if module is installed in Apps
- Verify addons path in Odoo configuration
- Check Odoo logs for errors

### Page Not Loading
- Verify route `/contactus` is accessible
- Check if website module is installed
- Clear browser cache

### Styling Issues
- Verify CSS file path in template
- Check browser console for 404 errors
- Ensure static assets are properly served

## Development

### Making Changes
1. Edit files in `custom-addons/contactus/`
2. Update module in Odoo (Apps → Update)
3. Refresh browser

### Adding New Features
1. Create new models in `models/` folder
2. Add controllers in `controllers/` folder
3. Create views in `views/` folder
4. Update `__manifest__.py` if needed

## Support

For issues or questions:
- Check Odoo logs
- Verify module installation
- Ensure all dependencies are met

## Notes

- The module uses Odoo 16.0 compatibility
- Responsive design works on all devices
- Arabic text support with proper RTL layout
- Form is currently static (no backend processing)
