import sys, traceback
print('cwd:', sys.path[0])
print('sys.path[0:5]:', sys.path[:5])
try:
    from schemas.faq_schema import FAQResponse
    print('Imported FAQResponse:', FAQResponse)
except Exception:
    traceback.print_exc()
    print('FAIL')
