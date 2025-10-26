import importlib, traceback
try:
    mod = importlib.import_module('schemas.faq_schema')
    print('initial import, module file:', getattr(mod,'__file__',None))
except Exception:
    print('initial import failed')
    traceback.print_exc()

try:
    mod = importlib.reload(mod)
    print('reload succeeded')
    print('dir after reload:', [n for n in dir(mod) if not n.startswith('__')])
except Exception:
    print('reload failed')
    traceback.print_exc()
