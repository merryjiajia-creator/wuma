# -*- coding: utf-8 -*-
'''生成2026-12-10快消品一物一码日报 index.html（内容来自 articles_2026_12_10.json）'''
import json
import html

with open('articles_2026_12_10.json', encoding='utf-8') as f:
    data = json.load(f)

DATE_CN = data['date_cn']
DATE_TAG = data['date_tag']
articles = data['articles']

# 归档导航：新增 2026-12-09，其余沿用既有顺序
archive_links = [
    '2026-12-09', '2026-12-08', '2026-12-07', '2026-12-04', '2026-12-03', '2026-12-02', '2026-12-01', '2026-11-30', '2026-11-27', '2026-11-26', '2026-11-24', '2026-11-23', '2026-11-20', '2026-11-19', '2026-11-18', '2026-11-17', '2026-11-16', '2026-11-13', '2026-11-12', '2026-11-11', '2026-11-10', '2026-11-09', '2026-11-06', '2026-11-05', '2026-11-04', '2026-11-03', '2026-11-02', '2026-10-30', '2026-10-29', '2026-10-28', '2026-10-27', '2026-10-23', '2026-10-22', '2026-10-20', '2026-10-19', '2026-10-16', '2026-10-15', '2026-10-14', '2026-10-13', '2026-10-12', '2026-10-10', '2026-09-30', '2026-09-29', '2026-09-28', '2026-09-24', '2026-09-23', '2026-09-22', '2026-09-21', '2026-09-20', '2026-09-18', '2026-09-17', '2026-09-16', '2026-09-15', '2026-09-14', '2026-09-13', '2026-09-12', '2026-09-11', '2026-09-10',
    '2026-09-09', '2026-09-08', '2026-09-07', '2026-09-04', '2026-08-27',
    '2026-08-26', '2026-08-25', '2026-08-21', '2026-08-20', '2026-08-19',
    '2026-08-18', '2026-08-14', '2026-08-13', '2026-08-12', '2026-08-11',
    '2026-08-10', '2026-08-07', '2026-08-06', '2026-08-05', '2026-08-04',
    '2026-07-31', '2026-07-30', '2026-07-29', '2026-07-28',
]

CSS = '''
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      background: #f5f7fa; color: #333; line-height: 1.8;
    }
    .container { max-width: 800px; margin: 0 auto; padding: 20px; }
    .header {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white; padding: 40px 30px; border-radius: 16px; text-align: center;
      margin-bottom: 30px; box-shadow: 0 10px 40px rgba(102, 126, 234, 0.3);
    }
    .header h1 { font-size: 28px; margin-bottom: 10px; font-weight: 700; }
    .header .date { font-size: 16px; opacity: 0.9; }
    .header .source { margin-top: 10px; font-size: 14px; opacity: 0.85; }
    .article {
      background: white; border-radius: 12px; padding: 30px; margin-bottom: 24px;
      box-shadow: 0 2px 12px rgba(0,0,0,0.06); transition: transform 0.2s;
    }
    .article:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,0.1); }
    .article-number {
      display: inline-block; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white; width: 32px; height: 32px; line-height: 32px; text-align: center;
      border-radius: 50%; font-weight: bold; margin-right: 12px; font-size: 14px;
    }
    .article h2 { font-size: 20px; color: #2d3748; margin-bottom: 16px; display: flex; align-items: center; }
    .article p { margin-bottom: 14px; text-align: justify; font-size: 15px; color: #4a5568; }
    .article .source-link { margin-top: 16px; padding-top: 16px; border-top: 1px dashed #e2e8f0; font-size: 13px; color: #718096; }
    .article .source-link a { color: #667eea; text-decoration: none; }
    .article .source-link a:hover { text-decoration: underline; }
    .keywords { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }
    .keyword-tag { background: #edf2f7; color: #4a5568; padding: 4px 12px; border-radius: 20px; font-size: 12px; }
    .footer { text-align: center; padding: 30px; color: #a0aec0; font-size: 13px; }
    .footer a { color: #667eea; text-decoration: none; }
    .archive-nav {
      background: white; border-radius: 12px; padding: 20px 30px;
      margin-bottom: 24px; box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    }
    .archive-nav h3 { font-size: 16px; color: #2d3748; margin-bottom: 12px; }
    .archive-nav a { display: inline-block; color: #667eea; text-decoration: none; margin-right: 16px; font-size: 14px; }
    .archive-nav a:hover { text-decoration: underline; }
    @media (max-width: 600px) {
      .header h1 { font-size: 22px; } .article { padding: 20px; } .article h2 { font-size: 17px; }
    }
'''

parts = []
parts.append('<!DOCTYPE html>')
parts.append('<html lang="zh-CN">')
parts.append('<head>')
parts.append('  <meta charset="UTF-8">')
parts.append('  <meta name="viewport" content="width=device-width, initial-scale=1.0">')
parts.append('  <title>快消品一物一码领域日报 - ' + DATE_CN.split(' ')[0] + '</title>')
parts.append('  <style>' + CSS + '  </style>')
parts.append('</head>')
parts.append('<body>')
parts.append('  <div class="container">')
parts.append('    <div class="header">')
parts.append('      <h1>快消品一物一码领域日报</h1>')
parts.append('      <div class="date">' + DATE_CN + '</div>')
parts.append('      <div class="source"> curated by 智选数字技术（广州）股份有限公司 - 精明购（IsmartGo）</div>')
parts.append('    </div>')
parts.append('    <div class="archive-nav">')
parts.append('      <h3>📁 历史日报归档</h3>')
for d in archive_links:
    parts.append('      <a href="./archive/report-' + d + '.html">' + d + '</a>')
parts.append('    </div>')

for i, a in enumerate(articles, 1):
    parts.append('    <div class="article">')
    parts.append('      <h2><span class="article-number">' + str(i) + '</span>' + html.escape(a['title']) + '</h2>')
    for p in a['paras']:
        parts.append('      <p>' + html.escape(p) + '</p>')
    srcs = '、'.join(
        '<a href="' + url + '" target="_blank">' + html.escape(name) + '</a>' for name, url in a['sources']
    )
    parts.append('      <div class="source-link">文章来源：' + srcs + '</div>')
    parts.append('      <div class="keywords">')
    for kw in a['keywords']:
        parts.append('        <span class="keyword-tag">' + html.escape(kw) + '</span>')
    parts.append('      </div>')
    parts.append('    </div>')

parts.append('    <div class="footer">')
parts.append('      <p>本日报由 <strong>智选数字技术（广州）股份有限公司 - 精明购（IsmartGo）</strong> 整理出品</p>')
parts.append('      <p>专注快消品一物一码营销，赋能饮料、休闲食品、酒水行业数字化增长</p>')
parts.append('      <p style="margin-top: 8px;">文章来源仅供参考，如有侵权请联系删除</p>')
parts.append('    </div>')
parts.append('  </div>')
parts.append('</body>')
parts.append('</html>')

out = '\n'.join(parts) + '\n'
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(out)
print('index.html written, bytes:', len(out.encode('utf-8')))
allkw = set()
for i, a in enumerate(articles, 1):
    chars = sum(len(p) for p in a['paras'])
    allkw.update(a['keywords'])
    print('文章%d: %d字 - %s' % (i, chars, a['title'][:44]))
req = ['饮料开盖扫码营销活动', '休闲食品一物一码营销', '一物一码营销互动', '红包机制和奖品设计', '提升复购', '再来一瓶']
print('关键词覆盖检查:')
for k in req:
    print('  %s: %s' % (k, 'OK' if k in allkw else 'MISSING'))
print('是否提及精明购:', '精明购' in out)
print('是否提及一码三域:', '一码三域' in out)
print('是否提及到家/到店/即时零售:', all(x in out for x in ['到家', '到店', '即时零售']))

# ===== 逐篇严格校验（每篇正文必须独立包含全部关键词 + 精明购 + 一码三域 + 到家/到店/即时零售）=====
print('=' * 50)
print('逐篇严格校验:')
all_pass = True
for i, a in enumerate(articles, 1):
    body = ''.join(a['paras'])
    miss = [k for k in req if k not in body]
    extra = []
    if '精明购' not in body:
        extra.append('精明购')
    if '一码三域' not in body:
        extra.append('一码三域')
    for x in ['到家', '到店', '即时零售']:
        if x not in body:
            extra.append(x)
    n = len(body)
    ok = (not miss) and (not extra) and (500 <= n <= 1000)
    if not ok:
        all_pass = False
    print('  文章%d %s 字数=%d 缺关键词=%s 缺其他=%s' % (i, 'PASS' if ok else 'FAIL', n, miss, extra))
print('逐篇校验总结:', 'ALL PASS' if all_pass else 'HAS FAILURE')
