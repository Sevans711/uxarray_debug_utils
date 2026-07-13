"""
File Purpose: generic tools that could be re-used anywhere, not specific to this package.
"""
import inspect
import importlib
import sys

import IPython  # for display

# ------- reload ------- #

def enable_reload(package='uxarray'):
    """smashes the import cache for the provided package, returning the list of affected modules.
    All modules starting with this name will be removed from sys.modules.
    This does not actually reload any modules.
    However, it means the next time import is called for those modules, they will be reloaded.
    returns tuple listing of all names of affected modules.

    package: str or module
        the package for which to enable reload. if module, use package.__name__.
    """
    if inspect.ismodule(package):
        package = package.__name__
    l = tuple(key for key in sys.modules.keys() if key.startswith(package+'.') or key == package)
    for key in l:
        del sys.modules[key]
    return l

def reload(package='uxarray_debug_utils', *, return_affected=False):
    """reloads the provided package and returns it.
    Similar to enable_reload(package); import package.

    package: str or module, default 'uxarray_debug_utils'
        the package to reload. if module, use package.__name__.
    return_affected: bool, default False
        if True, return a tuple of (reloaded_package, list of all affected package names),
        instead of just the reloaded package.

    NOTE: this reloads package but doesn't do it "in-place" (i.e. doesn't change the package variable).
    For example:
        import uxarray_debug_utils as uu
        import uxarray as ux0
        ux1 = uu.reload(ux0)
        ux1 is ux0 --> False, because ux0 points to the pre-reload version of the package.

    Thus, to use this method, you should instead assign the package to the result, for example:
        import uxarray_debug_utils as uu
        uu = uu.reload()

        # or, to reload a different package
        import mypackage as myp
        myp = uu.reload(myp)
    """
    if inspect.ismodule(package):
        package = package.__name__
    affected = enable_reload(package)
    result = importlib.import_module(package)
    return (result, affected) if return_affected else result


# ------- Sentinel; UNSET ------- #

class Sentinel:
    """Unique sentinel values. adapted from PEP 661.

    name: str
        str defining this sentinel. e.g. 'UNSET'
    repr: None or str
        str defining repr for this sentinel. None --> use name.
    module_name: None or str
        name of module where this sentinel was defined. None --> infer it.
    unique_includes_module: bool, default False
        whether to include module name in "uniqueness" of this sentinel.
        True --> calling Sentinel(name0) in module1 is a different object than Sentinel(name0) called in module2.
        False --> Sentinel(name0) produces the same object regardless of where it was called from.
        default False --> can access any sentinel value from any module, by providing its string.
            e.g. Sentinel('UNSET') is UNSET, always.

    will crash if name is already associated to a Sentinel which is not an instance cls. Example:
        class Subclass1(Sentinel): pass
        class Subclass2(Sentinel): pass
        A = Sentinel('SENTINEL_A')
        Subclass1('SENTINEL_A')  # crashes; A is not an instance of Subclass1.
        A is Sentinel('SENTINEL_A')  # True, and no crash.
        B = Subclass1('SENTINEL_B')
        B is Sentinel('SENTINEL_B')  # True; B is an instance of Sentinel, because Subclass1 is a subclass of Sentinel
        Subclass2('SENTINEL_B')  # crashes; B is not an instance of Subclass2.
    """
    _registry = {}  # registry of ALL Sentinel objects. (key: module_name-name, value: sentinel)
    # editing this dictionary directly might have unexpected consequences.

    def __new__(cls, name, repr=None, module_name=None, unique_includes_module=False):
        """return new Sentinel object."""
        # note, would've liked to use '*' before module_name here,
        #    but not sure how to handle keyword-only arguments in __reduce__.
        name = str(name)
        repr = str(repr) if repr else name
        if module_name is None:
            try:
                module_name = sys._getframe(1).f_globals.get("__name__", "__main__")
            except (AttributeError, ValueError):
                module_name = __name__

        if unique_includes_module:
            registry_key = f"{module_name}-{name}"
        else:
            registry_key = name

        sentinel = cls._registry.get(registry_key, None)
        if sentinel is not None:
            if isinstance(sentinel, cls):
                return sentinel
            else:
                errmsg = (
                    f"Sentinel with name={name!r} already exists, but is not an instance of cls={cls}."
                    f"\nThe existing sentinel is: {sentinel!r}, an object with type={type(sentinel)}."
                )
                raise TypeError(errmsg)

        sentinel = super().__new__(cls)
        sentinel.name = name
        sentinel.repr = repr
        sentinel.module_name = module_name
        sentinel.unique_includes_module = unique_includes_module

        return cls._registry.setdefault(registry_key, sentinel)

    def __repr__(self):
        return self.repr

    def __reduce__(self):
        return (
            self.__class__,
            (
                self.name,
                self.repr,
                self.module_name,
                self.unique_includes_module,
            ),
        )


UNSET = Sentinel("UNSET")


# ------- pytools ------- #

def printsource(obj, *, module=True, as_str=False):
    '''prints source code for object (e.g. call this on a function or class).
    module: bool
        whether to also tell module & type info about this object.
    as_str: bool
        if True, return result as a string instead of printing it.
    '''
    result = ''
    if module:
        if inspect.ismodule(obj):
            topline = f'module {obj.__name__}'
        else:
            mod = inspect.getmodule(obj)
            if mod is None:
                raise TypeError(f'inspect.getmodule(obj) is None, for obj with type={type(obj)}')
            else:
                mod = mod.__name__
            topline = f'{type(obj).__name__} {obj.__name__!r} from module {mod}'
        buffer = '-' * len(topline)  # line like "--------" of length len(topline)
        result += '# ' + topline + '\n'
        result += '# ' + buffer + '\n'
    result += str(inspect.getsource(obj))
    if as_str:
        return result
    else:
        print(result)

def displaysource(obj, *, module=True):
    '''display sourcecode for obj, including syntax highlighting. See also: printsource.
    module: bool
        whether to also tell module & type info about this object.
    '''
    source = printsource(obj, module=module, as_str=True)
    IPython.display.display(IPython.display.Code(source, language='python'))
