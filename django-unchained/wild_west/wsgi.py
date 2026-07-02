"""
WSGI config for wild_west project.
"""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wild_west.settings')
application = get_wsgi_application()
