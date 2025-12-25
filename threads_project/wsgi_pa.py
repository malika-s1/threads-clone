import os
import sys

path = os.path.expanduser('~/yourusername/threads_clone')
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'threads_project.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

