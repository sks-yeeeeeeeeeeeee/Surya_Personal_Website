# Flask Portfolio Website

This is a Flask conversion of Surya Surapaneni's portfolio website. The original HTML website has been converted to a Flask application with all content embedded in the Python file.

## Files Structure

- `app.py` - Main Flask application with all HTML content embedded
- `static/styles.css` - All CSS styling for the website
- `static/images/` - All images used by the website
- `requirements.txt` - Python dependencies

## Setup and Running

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the Flask application:
   ```bash
   python app.py
   ```

3. Open your browser and go to `http://127.0.0.1:5000`

## Features

- All original HTML pages converted to Flask routes
- Contact form with server-side validation
- Responsive design maintained
- All images and styling preserved
- Navigation between pages
- Thank you page after form submission

## Routes

- `/` - Home page
- `/about` - About page
- `/resume` - Resume page
- `/projects` - Projects overview
- `/projects/case-analytics-ops` - Case Analytics Ops project brief
- `/projects/ai-strategy-simulator` - AI Strategy Simulator project brief
- `/contact` - Contact page with form
- `/thank-you` - Thank you page after form submission

The Flask application maintains all the functionality of the original HTML website while providing server-side form handling and dynamic content generation.
