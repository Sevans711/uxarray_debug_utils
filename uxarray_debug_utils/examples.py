"""
File Purpose: quick / convenient reference to example data
E.g., this includes gridpath and datasetpath from uxarray's pytest.
"""
import builtins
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

def tutorial_dss():
    """returns dict of {key: opened ds} for all uxarray.tutorial examples with a dataset
    (i.e. not just a grid file.)
    """
    result = {}
    for key, tds in ux.tutorial.DATASETS.items():
        if tds.data is not None:
            result[key] = ux.tutorial.open_dataset(key)
    return result

def tutorial_dss_sizes(*, print=False):
    """returns (or prints, if print=True) dict of {key: ds.sizes} for all tutorial datasets.
    See also: tutorial_dss, to get the dict of datasets.
    (Converts ds.sizes to dict, to make it prettier to look at, instead of Frozen.)
    """
    result = {}
    dss = tutorial_dss()
    for key, ds in dss.items():
        result[key] = dict(ds.sizes)
    if print:
        for key, sizes in result.items():
            builtins.print(f"{key:>30s}: {sizes}")
    else:
        return result

def tutorial_dss_keys():
    """returns tuple of keys for all uxarray.tutorial examples with a dataset (not just a grid)."""
    return tuple(tutorial_dss().keys())
