"""End-to-end POST /generate test via Flask test client."""
import sys, os, traceback
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.dirname(__file__))

try:
    from app import app

    form_data = {
        'quotation_date': '2026-05-03',
        'quote_method': 'phone',
        'quotation_name': '無線鍵盤及光學鼠（套裝）',
        'item_name': ['無線鍵盤', '光學鼠'],
        'item_qty': ['10', '10'],
        'supplier_a_name': 'ABC 電腦有限公司',
        'supplier_a_tel': '2345 6789',
        'supplier_a_price': ['320', '180'],
        'supplier_a_total': '5000',
        'supplier_b_name': 'XYZ Tech Ltd.',
        'supplier_b_tel': '3456 7890',
        'supplier_b_price': ['350', '200'],
        'supplier_b_total': '5500',
        'recommended': 'A',
        'price_type': 'lower',
        'item_category': 'consumable',
        'department': '電腦科',
        'purpose': '電腦室日常教學使用',
        'delivery_date': '2026-06-01',
        'funding_source': 'IT Development Fund',
        'requestor_name': '陳大文',
        'requestor_rank': '助理教席',
        'requestor_date': '2026-05-03',
        'dept_head_name': '李老師',
        'dept_head_rank': '科主任',
        'dept_head_date': '2026-05-03',
    }

    with app.test_client() as c:
        resp = c.post('/generate', data=form_data)
        ct = resp.content_type
        size = len(resp.data)
        ok = resp.status_code == 200 and 'wordprocessingml' in ct

    with open('C:/aischool/quotation/test_e2e_result.txt', 'w', encoding='utf-8') as f:
        if ok:
            f.write(f'SUCCESS\nStatus: {resp.status_code}\nContent-Type: {ct}\nDocx size: {size} bytes')
        else:
            f.write(f'FAIL\nStatus: {resp.status_code}\nContent-Type: {ct}\nBody: {resp.data[:500].decode("utf-8","replace")}')

except Exception:
    with open('C:/aischool/quotation/test_e2e_result.txt', 'w', encoding='utf-8') as f:
        f.write('ERROR\n' + traceback.format_exc())
