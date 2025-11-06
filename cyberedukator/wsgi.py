"""
WSGI config for cyberedukator project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cyberedukator.settings')

application = get_wsgi_application()
