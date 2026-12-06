"""Re-apply the shared header/footer to hand-edited pages and the sample template."""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import header, footer, why_block, REPO
def swap(path, p, cta):
    f = REPO / path if not str(path).startswith('/') else pathlib.Path(path)
    s = f.read_text()
    s, a = re.subn(r'<header class="site-header">.*?</header>', lambda m: header(p, cta), s, flags=re.S)
    s, b = re.subn(r'<footer class="site-footer">.*?</footer>', lambda m: footer(p), s, flags=re.S)
    assert a == 1 and b == 1, path
    f.write_text(s)
swap('he/index.html', 'he/', '#start')
swap('he/boq/index.html', 'he/boq/', '#start')
swap('he/company/index.html', 'he/company/', '../#start')
swap(str(pathlib.Path(__file__).parent / 'sample_template.html'), 'he/sample/', '../boq/#start')
print('chrome ok')
