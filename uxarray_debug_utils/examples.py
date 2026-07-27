"""
File Purpose: quick / convenient reference to example data
E.g., this includes gridpath and datasetpath from uxarray's pytest.
"""
import os

import uxarray as ux


def meshfiles_path(*args):
    """returns abspath to uxarray/test/meshfiles, joined with *args if any provided.
    E.g., meshfiles_path("ugrid", "quad-hexagon", "grid.nc")
        --> uxarray/test/meshfiles/ugrid/quad-hexagon/grid.nc
    """
    result = os.path.join(ux.__file__, '..', '..', 'test', 'meshfiles', *args)
    return os.path.abspath(result)

# aliases to meshfiles_path, to mimic uxarray autotests syntax
gridpath = meshfiles_path
datasetpath = meshfiles_path
# another alias to meshfiles_path, for convenience
datapath = meshfiles_path
