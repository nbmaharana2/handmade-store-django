import re

path = 'store/templates/store/index.html'
html = open(path, encoding='utf-8').read()

def remove_old(match):
    card = match.group(0)
    # Database card lo {{ product }} untundi, adhi unchali
    # Patha card lo undadu, adhi delete cheyali
    return card if '{{' in card else ''

new_html = re.sub(r'<article class="card">.*?</article>', remove_old, html, flags=re.S)
open(path, 'w', encoding='utf-8').write(new_html)
print('Old cards deleted!')