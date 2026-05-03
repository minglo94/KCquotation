"""Test that Flask app can be imported and form template renders."""
import sys, os, traceback
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.dirname(__file__))

try:
    from app import app
    with app.test_client() as c:
        resp = c.get('/')
        assert resp.status_code == 200, f'GET / returned {resp.status_code}'
        html = resp.data.decode('utf-8')
        assert '報價表' in html, 'Missing Chinese title in rendered HTML'
        assert 'quotation_date' in html, 'Missing form field'
        assert 'supplier_a_name' in html, 'Missing supplier A field'
    with open('C:/aischool/quotation/test_app_result.txt', 'w', encoding='utf-8') as f:
        f.write('SUCCESS\nGET / returned 200 OK\nHTML length: ' + str(len(html)))
except Exception:
    with open('C:/aischool/quotation/test_app_result.txt', 'w', encoding='utf-8') as f:
        f.write('ERROR\n' + traceback.format_exc())
