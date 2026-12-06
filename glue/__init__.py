import os
import sys

# pyWL (since its 2018 restructure) uses top level modules (config, db, pywl),
# so its directory has to be on the python path
_pywl_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pyWL')
if _pywl_dir not in sys.path:
    sys.path.insert(0, _pywl_dir)
