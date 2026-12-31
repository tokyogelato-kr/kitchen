import subprocess,shutil,re
s=open('/home/claude/app/index.html').read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
s=re.sub(r'<meta name="claude:search"[^>]*>\n?','<meta name="robots" content="noindex,nofollow"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="도쿄젤라또"><meta name="theme-color" content="#ffffff"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon.png?2"><link rel="icon" href="icon.png?2">\n',s)
R('data-v="targets">기준</button></nav>','data-v="targets">기준</button><button id="nav-manage" data-a="nav" data-v="manage">관리</button></nav>')
R('<button id="nav-manage"','<button id="nav-sched" onclick="window.WEB?.sched()">근무표</button><button id="nav-manage"')
R("v==='targets'?vTar():vList();","v==='targets'?vTar():v==='manage'?head(window.WEB?.title()||'관리')+'<main><div id=web></div></main>':vList();")
R("for(const n of['recipes','production','ingredients','targets'])$(","for(const n of['recipes','production','ingredients','targets','manage'])$(")
R("if(['recipes','production','ingredients','targets','recipe'].includes(h)","if(['recipes','production','ingredients','targets','manage','recipe'].includes(h)")
R(" fit();if(top)scrollTo(0,0);keep()}"," const w=$('#web');if(w)window.WEB?.mount(w);fit();if(top)scrollTo(0,0);keep()}")
s=s.replace("</style>",".gated>*:not(#gate){display:none!important}#gate{min-height:100vh;display:grid;place-items:center;padding:24px;background:#fff}.gb{width:100%;max-width:340px;text-align:center}.gb h1{margin:8px 0 20px}.gb form{text-align:left}.gb label{display:block;font-size:13px;color:var(--soft);margin-bottom:12px}.gb input{width:100%;margin-top:4px}.gb form button{width:100%}.gb [role=alert]{color:var(--bad);font-size:14px;min-height:1.4em;margin:0 0 8px}label.fb{display:flex;align-items:center;justify-content:center;min-height:44px;border:1px solid var(--line);border-radius:10px;padding:8px 14px;color:var(--ink)!important;font-size:15px!important;font-weight:500;cursor:pointer;text-align:center}.fb input{position:absolute;opacity:0;width:1px;height:1px}.wm{border-top:1px solid var(--line)}.wm .wl{border:0}.wl small{display:block;font-size:12px}.wl em{font-style:normal;color:var(--bad);font-weight:700}.ws{background:var(--base);border-radius:10px;padding:10px 12px;margin-bottom:10px}.ws>label{font-size:13px;color:var(--soft)}.wc{display:flex;align-items:center;gap:10px;margin-top:10px;color:var(--ink)!important;font-size:15px!important}.wc input{width:20px;height:20px;min-height:0;margin:0;flex:none;accent-color:var(--hot)}.wc small{display:block;font-size:12px}.wt{display:grid;grid-template-columns:1fr 1fr;gap:2px 10px}.wt label{display:flex;align-items:center;gap:8px;min-height:38px;font-size:15px}.wt input{width:20px;height:20px;min-height:0;margin:0;accent-color:var(--hot)}nav button[hidden]{display:none}#schf{position:fixed;inset:0;width:100%;height:100%;border:0;background:#f3f4f4;z-index:20}#schf[hidden]{display:none}nav{gap:2px!important;padding-inline:8px!important}[hidden]{display:none!important}nav button{min-height:44px}@media(pointer:coarse){body{padding-bottom:90px!important}}[data-a=pwk]{min-width:44px;font-size:20px}.pi{grid-template-columns:24px minmax(0,1fr) 54px 46px 34px;gap:4px}.pi>button:last-child{min-width:34px;min-height:36px}[data-a=prm]{min-width:34px;min-height:36px}.ws>label+label{display:block;margin-top:8px}.wl{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px;align-items:center;border-top:1px solid var(--line);padding:6px 0}\n</style>",1)
R("<main><p>${esc(err)}</p></main>`","<main><p>${esc(err)}</p><button class=\"p\" style=\"width:100%\" onclick=\"location.reload()\">다시 불러오기</button></main>`")
R("const v=S.view==='recipe'&&!S.draft?'recipes':S.view;","const v=WEB.view(S.view==='recipe'&&!S.draft?'recipes':S.view);")
R("['log','기록'],['stat','분석']].map(","['log','기록'],['stat','분석']].filter(([v])=>WEB.has(v)).map(")
R("aria-pressed=\"${(S.pt||'plan')===v}\"","aria-pressed=\"${WEB.sub(S.pt||'plan')===v}\"")
R("const pt=S.pt||'plan';","const pt=WEB.sub(S.pt||'plan');")
R('<div class="vs" style="--n:4">${[[','<div class="vs" style="--n:${WEB.nsub()}">${[[')
R("const locked=()=>!!S.id","const locked=()=>!!S.id&&WEB.ro()||!!S.id")
R(" ask:()=>{"," ask:()=>{if(WEB.ro())return toast('레시피를 고칠 권한이 없어요.');")
R(" new:()=>{"," new:()=>{if(WEB.ro())return toast('레시피를 고칠 권한이 없어요.');")
R("ing:d=>{if(","ing:d=>{if(!WEB.has('ingredients'))return toast('재료 화면은 볼 수 없게 되어 있어요.');if(")
i=s.index('<script');import time
V=str(int(time.time()))
s=s[:i]+f'<script>window.VER="{V}"</script><script src="boot.js?{V}"></script>'+s[i:]
h=open('/home/claude/app/sched.html').read();assert h.count('<script>\n{')==1
h=h.replace('<script>\n{',f'<script>window.VER="{V}";window.PAGE="sched"</script><script src="boot.js?{V}"></script>\n<script>\n{{');open('site/sched.html','w').write(h)
open('site/ver.txt','w').write(V)
s=s.replace('src="logo.png"','src="logo.png?2"');open('site/index.html','w').write(s)
subprocess.run(['npx','esbuild','src/boot.js','--bundle','--minify','--format=iife','--target=es2021','--outfile=site/boot.js','--log-level=error'],check=True)
shutil.copy('logo-clean.png','site/logo.png');shutil.copy('firestore.rules','site/../firestore.rules') if False else None
from PIL import Image
l=Image.open('logo-clean.png').convert('RGBA').resize((384,384),Image.LANCZOS);c=Image.new('RGB',(512,512),'white');c.paste(l,((512-l.width)//2,(512-l.height)//2),l);c.save('site/icon.png')
open('site/manifest.webmanifest','w').write('{"name":"도쿄젤라또","short_name":"도쿄젤라또","start_url":"./","scope":"./","display":"standalone","background_color":"#ffffff","theme_color":"#ffffff","icons":[{"src":"icon.png?2","sizes":"512x512","type":"image/png"}]}')
open('site/.nojekyll','w').close()
