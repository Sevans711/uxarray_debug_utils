"""
Package purpose: tiny utils to help with debugging uxarray.
Highly specific to uxarray.
"""

__version__ = "2026.7.0-dev"

from .benchmarking import peak_allocated
from .crs import projections
from .examples import (
    meshfiles_path, gridpath, datasetpath, datapath,
    tutorial_dss, tutorial_dss_sizes, tutorial_dss_keys,
)
from .profile import Profile
from .utils import (
    enable_reload, reload,
    Sentinel, UNSET,
    printsource, displaysource,
)
from .versions import (
    dependency_versions, versions, print_versions,
)
