# -*- coding: utf-8 -*-
import base64, json, subprocess, os
REPO='merryjiajia-creator/wuma'
GH=r'./bin/gh.exe'

def sh(args, inp=None):
    return subprocess.run(args, input=inp, capture_output=True, text=True, encoding='utf-8')

def put(path, local, msg, sha=None):
    content = base64.b64encode(open(local,'rb').read()).decode()
    payload={'message':msg,'content':content,'branch':'main'}
    if sha: payload['sha']=sha
    tmp='_payload.json'
    json.dump(payload, open(tmp,'w',encoding='utf-8'), ensure_ascii=False)
    r=sh([GH,'api','-X','PUT',f'repos/{REPO}/contents/{path}','--input',tmp])
    os.remove(tmp)
    print(path, 'rc=',r.returncode)
    print(r.stdout[:300])
    print(r.stderr[:300])
    return r.returncode==0

# 1) 新建 archive/report-2026-12-09.html
put('archive/report-2026-12-09.html','archive/report-2026-12-09.html','Add archive report 2026-12-09')

# 2) 更新 index.html（取最新 sha）
r=sh([GH,'api',f'repos/{REPO}/contents/index.html','--jq','.sha'])
sha=r.stdout.strip()
print('index sha', sha)
put('index.html','index.html','Update daily report 2026-12-10', sha)
