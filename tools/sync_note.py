#!/usr/bin/env python3
"""note の記事一覧 (RSS) を読み、はじめに (about) の「日々の気づき」とプロフィールの「プロジェクト実績」のカードを書き換える。
Studio が自動で並べていたのと同じ規則で作る: 本文は HTML を外した文字の先頭100字、超えたら「...」。
GitHub Actions から1日1回動かす (.github/workflows/sync-note.yml)。標準ライブラリだけで動く。"""
import re, sys, html, urllib.request, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGETS = [
    # ページ, RSS, カードを並べる枠の印, カードの印, 題名の印, 本文の印, 本文の後ろに付く文字
    dict(page='about.html', rss='https://note.com/hideo_teramura/rss',
         box='c935813b', card='39508e1c', title='9b4e9519', body='31120eb7', tail=' '),
    dict(page='profile.html', rss='https://note.com/hideo_teramura/m/ma5065c11b312/rss',
         box='a1a6f423', card='843898cb', title='ef79d0d0', body='7567fa54', tail=''),
]
LIMIT = 100

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (site sync)'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode('utf-8')

def parse(rss):
    out = []
    for it in re.findall(r'<item>(.*?)</item>', rss, re.S):
        g = lambda pat: (re.search(pat, it, re.S) or [None, ''])[1]
        out.append(dict(
            title=html.unescape(g(r'<title>(.*?)</title>')).strip(),
            link=g(r'<link>(.*?)</link>').strip(),
            thumb=html.unescape(g(r'<media:thumbnail>(.*?)</media:thumbnail>')).strip(),
            desc=g(r'<description><!\[CDATA\[(.*?)\]\]></description>'),
        ))
    return out

def excerpt(desc):
    text = html.unescape(re.sub(r'<[^>]+>', '', desc))
    return text[:LIMIT] + '...' if len(text) > LIMIT else text

def esc(s):
    return html.escape(s, quote=False)

def card_span(s, t):
    """枠の中のカード (<a ... data-s-カードの印 ...>...</a>) が並ぶ範囲を返す。"""
    m = re.search(r'<div data-s-%s[^"]*=""[^>]*>' % t['box'], s)
    if not m:
        raise SystemExit(f"{t['page']}: 枠が見つからない")
    cards = list(re.finditer(r'<a [^>]*data-s-%s[^>]*>.*?</a>' % t['card'], s[m.end():], re.S))
    if not cards or cards[0].start() != 0:
        raise SystemExit(f"{t['page']}: カードが見つからない")
    end = 0
    for c in cards:
        if c.start() != end:
            break
        end = c.end()
    return m.end(), m.end() + end, cards[0].group(0), sum(1 for c in cards if c.end() <= end)

def build(template, item, t):
    c = re.sub(r' data-r-[^=\s]*=""', '', template)
    c = re.sub(r'href="[^"]*"', 'href="%s"' % esc(item['link']), c, count=1)
    c = re.sub(r'(<img [^>]*src=")[^"]*(")', lambda m: m.group(1) + esc(item['thumb']) + m.group(2), c, count=1)
    c = re.sub(r'(<p [^>]*data-s-%s[^>]*>).*?(</p>)' % t['title'], lambda m: m.group(1) + esc(item['title']) + m.group(2), c, count=1, flags=re.S)
    c = re.sub(r'(<p [^>]*data-s-%s[^>]*>).*?(</p>)' % t['body'], lambda m: m.group(1) + esc(excerpt(item['desc']) + t['tail']) + m.group(2), c, count=1, flags=re.S)
    return c

def main():
    changed = []
    for t in TARGETS:
        path = ROOT / t['page']
        s = path.read_text(encoding='utf-8')
        start, end, template, count = card_span(s, t)
        items = parse(fetch(t['rss']))[:count]
        if len(items) < count:
            raise SystemExit(f"{t['page']}: 記事が {len(items)} 件しかない (要 {count})")
        new = s[:start] + ''.join(build(template, it, t) for it in items) + s[end:]
        if new != s:
            path.write_text(new, encoding='utf-8')
            changed.append(t['page'])
    print('changed:', ', '.join(changed) or 'none')

if __name__ == '__main__':
    main()
