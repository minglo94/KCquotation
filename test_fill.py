"""Quick smoke-test for fill_quotation.py"""
import sys, os, traceback
sys.path.insert(0, os.path.dirname(__file__))

try:
    from fill_quotation import fill_quotation
    data = {
        'quotation_date': '2026-05-03',
        'quote_method': 'phone',
        'quotation_name': '無線鍵盤及光學鼠（套裝）',
        'items': [
            {'name': '無線鍵盤', 'qty': 10},
            {'name': '光學鼠', 'qty': 10},
        ],
        'supplier_a': {
            'name': 'ABC 電腦有限公司',
            'tel': '2345 6789',
            'prices': [320.0, 180.0],
            'total': 5000.0,
        },
        'supplier_b': {
            'name': 'XYZ Tech Ltd.',
            'tel': '3456 7890',
            'prices': [350.0, 200.0],
            'total': 5500.0,
        },
        'recommended': 'A',
        'use_lower_price': True,
        'higher_price_reason': '',
        'fewer_suppliers_reason': '',
        'item_category': 'consumable',
        'category_other': '',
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

    out = fill_quotation(data)
    with open('C:/aischool/quotation/test_result.txt', 'w', encoding='utf-8') as f:
        f.write('SUCCESS\nOutput: ' + out)
    print('SUCCESS:', out)

except Exception:
    err = traceback.format_exc()
    with open('C:/aischool/quotation/test_result.txt', 'w', encoding='utf-8') as f:
        f.write('ERROR\n' + err)
    print('ERROR:', err)
