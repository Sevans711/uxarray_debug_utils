"""
File Purpose: tools related to versions.
"""

import importlib.metadata as im
import sys

import packaging.requirements as pr

from .utils import UNSET

def dependency_versions(package, *, default=UNSET):
    """returns dict of verions of package_name and all optional dependencies.
    package: str or module
        the package for which to get versions of dependencies.
    default: UNSET or any value
        if provided, use this as the default for anything where can't find version.
        else, those things will not be included in the result.
    Dependencies will be sorted alphabetically by name,
        but with anything missing (i.e. where version can't be found) at the end of the list.
    """
    result = {}
    package_name = package if isinstance(package, str) else package.__name__
    result[package_name] = im.version(package_name)
    deps = im.requires(package_name)
    if deps is None:
        return result
    deps_result = {}
    dep_names = [pr.Requirement(dep).name for dep in deps]
    for name in sorted(dep_names):
        try:
            deps_result[name] = im.version(name)
        except im.PackageNotFoundError:
            if default is not UNSET:
                deps_result[name] = default
    # style: sort missing versions to the end of the list
    deps_result = dict(sorted(deps_result.items(), key=lambda x: (x[1] is None, x[0])))
    result = {**result, **deps_result}
    return result

def versions(package='uxarray'):
    """import uxarray and try to import all optional dependencies of uxarray (or `package`)
    return a dict of:
        'Python': python version,
        'uxarray': uxarray version,
        dependency: dependency version or None (if couldn't import)
    Dependencies will be sorted alphabetically by name,
        but with anything missing (i.e. where version can't be found) at the end of the list.

    package: str or module, default 'uxarray'
        the package for which to get versions of dependencies.
    """
    result = {}
    result["Python"] = sys.version
    dep_versions = dependency_versions(package, default=None)
    return {**result, **dep_versions}

def print_versions(package='uxarray'):
    """print the result of versions() in a nice format."""
    v = versions(package)
    max_len = max(len(k) for k in v.keys())
    for k, val in v.items():
        print(f"{k:>{max_len}}: {val}")
