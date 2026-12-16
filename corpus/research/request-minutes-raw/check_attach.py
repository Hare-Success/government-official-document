import re, sys
for f in sys.argv[1:]:
    h = open(f, encoding='utf-8').read()
    print('==', f, len(h))
    for m in re.finditer(r'(?i)(pdf|docx?|附件|下载)', h):
        s = h[max(0, m.start() - 100):m.start() + 150].replace('\n', ' ')
        print('  ...', s[:240])
