"""
ocr_extract.py
Phase 2: AI OCR extraction from supplier quotation images/PDFs.
Calls Claude API (claude-opus-4-6) with vision to extract structured data.
"""

import base64
import json
import os

try:
    import anthropic
    from dotenv import load_dotenv
    _DEPS_OK = True
except ImportError:
    _DEPS_OK = False


def _load_client():
    if not _DEPS_OK:
        raise ImportError('Install: pip install anthropic python-dotenv')
    load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))
    api_key = os.environ.get('ANTHROPIC_API_KEY')
    if not api_key:
        raise ValueError('ANTHROPIC_API_KEY not set in .env')
    return anthropic.Anthropic(api_key=api_key)


EXTRACT_PROMPT = """你是一個採購文件助手。請仔細分析這份供應商報價單（圖片或 PDF），提取以下資訊並以 JSON 格式回傳：

{
  "supplier_name": "供應商公司名稱",
  "supplier_tel": "電話號碼",
  "quotation_date": "報價日期 (YYYY-MM-DD 格式，如無法確定則填 null)",
  "items": [
    {
      "name": "物品名稱/規格",
      "qty": 數量 (整數),
      "unit_price": 單價 (數字，不含貨幣符號),
      "subtotal": 小計 (數字，如沒有則填 null)
    }
  ],
  "total": 總價 (數字，不含貨幣符號),
  "currency": "貨幣 (通常為 HKD)",
  "notes": "備註或其他重要資訊（如有）"
}

規則：
1. 數字只填數字，不含 $、HKD、逗號等符號
2. 如某欄位在圖片中找不到，填 null
3. 只回傳 JSON，不要任何解釋文字
"""


def extract_from_image(image_bytes: bytes, media_type: str = 'image/jpeg') -> dict:
    """
    Extract quotation data from an image or PDF using Claude.

    Args:
        image_bytes: Raw file bytes
        media_type: MIME type — images: 'image/jpeg'|'image/png'|'image/webp'|'image/gif'
                                  PDF:    'application/pdf'

    Returns:
        dict with extracted fields, or {'error': message} on failure
    """
    try:
        client = _load_client()
        file_b64 = base64.standard_b64encode(image_bytes).decode('utf-8')

        # Build the file content block: PDF uses 'document' type, images use 'image'
        if media_type == 'application/pdf':
            file_block = {
                'type': 'document',
                'source': {
                    'type': 'base64',
                    'media_type': 'application/pdf',
                    'data': file_b64,
                },
            }
        else:
            file_block = {
                'type': 'image',
                'source': {
                    'type': 'base64',
                    'media_type': media_type,
                    'data': file_b64,
                },
            }

        message = client.messages.create(
            model='claude-opus-4-6',
            max_tokens=1024,
            messages=[
                {
                    'role': 'user',
                    'content': [
                        file_block,
                        {
                            'type': 'text',
                            'text': EXTRACT_PROMPT,
                        },
                    ],
                }
            ],
        )

        raw = message.content[0].text.strip()
        # Strip markdown code fences if present
        if raw.startswith('```'):
            lines = raw.split('\n')
            raw = '\n'.join(lines[1:-1]) if lines[-1].strip() == '```' else '\n'.join(lines[1:])

        return json.loads(raw)

    except json.JSONDecodeError as e:
        return {'error': f'JSON parse error: {e}', 'raw': raw}
    except Exception as e:
        return {'error': str(e)}


def deps_available() -> bool:
    """Check if Phase 2 dependencies are installed."""
    return _DEPS_OK
