import subprocess, sys, traceback
try:
    result = subprocess.run(
        [sys.executable, '-m', 'pip', 'install', 'flask', 'python-dotenv'],
        capture_output=True, text=True, timeout=120
    )
    out = result.stdout + result.stderr
    with open('C:/aischool/quotation/install_out.txt', 'w', encoding='utf-8') as f:
        f.write(out)
except Exception:
    with open('C:/aischool/quotation/install_out.txt', 'w', encoding='utf-8') as f:
        f.write(traceback.format_exc())
