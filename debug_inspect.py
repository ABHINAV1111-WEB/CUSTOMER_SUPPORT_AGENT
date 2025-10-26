import importlib, inspect, traceback
try:
    mod = importlib.import_module('schemas.faq_schema')
    print('module:', mod)
    print('file:', getattr(mod, '__file__', None))
    print('dir:', sorted([name for name in dir(mod) if not name.startswith('__')]))
    try:
        src = inspect.getsource(mod)
        print('\n--- source ---\n', src)
    except Exception as e:
        print('could not get source:', e)
except Exception:
    traceback.print_exc()
    print('IMPORT FAILED')
