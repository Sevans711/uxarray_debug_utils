"""
File Purpose: stuff related to cartopy.crs
"""
import warnings

import cartopy.crs as ccrs

def projections(convert_to='instance', *, include_local=True, errors='ignore', skip_private=True):
    """returns a list of all cartopy.crs projections.
    convert_to: 'instance', 'class', or 'name', default 'instance'
        'instance' --> return a list of instances of the projection classes.
                    (instantiated with no arguments.)
        'class' --> return a list of the projection classes themselves.
        'name' --> return a list of the names of the projection classes.
    include_local: bool or 'only', default True
        whether to include projections local to a particular area.
            These are: EuroPP, LambertZoneII, OSGB, OSNI.
        True --> yes, include them.
        False --> no, do not include them.
        'only' --> only include these local projections; exclude all other projections.
    errors: 'ignore', 'warn', or 'raise', default 'ignore'
        'ignore' --> skip any projection classes that can't be instantiated with no arguments.
        'warn' --> issue a warning for any failures.
        'raise' --> raise an exception for any failures.
    skip_private: bool, default True
        if True, skip any projection classes whose names start with '_'.
    """
    result = []
    LOCAL_PROJECTIONS = {'EuroPP', 'LambertZoneII', 'OSGB', 'OSNI'}
    for name in dir(ccrs):
        if skip_private and name.startswith('_'):
            continue
        if include_local == 'only' and name not in LOCAL_PROJECTIONS:
            continue
        elif not include_local and name in LOCAL_PROJECTIONS:
            continue
        obj = getattr(ccrs, name)
        if isinstance(obj, type) and issubclass(obj, ccrs.Projection) and obj is not ccrs.Projection:
            if convert_to == 'instance':
                try:
                    result.append(obj())
                except Exception as err:
                    if errors == 'raise':
                        raise
                    elif errors == 'warn':
                        warnings.warn(f"Could not instantiate {name}: {err}")
                    else:
                        assert errors == 'ignore'
                        continue
            elif convert_to == 'class':
                result.append(obj)
            else:
                assert convert_to == 'name'
                result.append(name)
    return result
