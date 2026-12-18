
# flake8: noqa

# Import all APIs into this package.
# If you have many APIs here with many many models used in each API this may
# raise a `RecursionError`.
# In order to avoid this, import only the API that you directly need like:
#
#   from .api.edit_api import EditApi
#
# or import this package, but before doing it, use:
#
#   import sys
#   sys.setrecursionlimit(n)

# Import APIs into API package:
from shotstack_sdk.api.edit_api import EditApi
from shotstack_sdk.api.ingest_api import IngestApi
from shotstack_sdk.api.serve_api import ServeApi
