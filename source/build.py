import subprocess,shutil,re
s=open('/home/claude/app/index.html').read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
s=re.sub(r'<meta name="claude:search"[^>]*>\n?','<meta name="robots" content="noindex,nofollow"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="도쿄젤라또"><meta name="theme-color" content="#ffffff"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon.png?2"><link rel="icon" href="icon.png?2">\n',s)
R('data-v="targets">기준</button></nav>','data-v="targets">기준</button><button id="nav-manage" data-a="nav" data-v="manage">관리</button></nav>')
R("v==='targets'?vTar():vList();","v==='targets'?vTar():v==='manage'?head(window.WEB?.title()||'관리')+'<main><div id=web></div></main>':vList();")
R("for(const n of['recipes','production','ingredients','targets'])$(","for(const n of['recipes','production','ingredients','targets','manage'])$(")
R("if(['recipes','production','ingredients','targets','recipe'].includes(h)","if(['recipes','production','ingredients','targets','manage','recipe'].includes(h)")
R(" fit();if(top)scrollTo(0,0);keep()}"," const w=$('#web');if(w)window.WEB?.mount(w);fit();if(top)scrollTo(0,0);keep()}")
s=s.replace("</style>",".gated>*:not(#gate){display:none!important}#gate{min-height:100vh;display:grid;place-items:center;padding:24px;background:#fff}.gb{width:100%;max-width:340px;text-align:center}.gb h1{margin:8px 0 20px}.gb form{text-align:left}.gb label{display:block;font-size:13px;color:var(--soft);margin-bottom:12px}.gb input{width:100%;margin-top:4px}.gb form button{width:100%}.gb [role=alert]{color:var(--bad);font-size:14px;min-height:1.4em;margin:0 0 8px}label.fb{display:flex;align-items:center;justify-content:center;min-height:44px;border:1px solid var(--line);border-radius:10px;padding:8px 14px;color:var(--ink)!important;font-size:15px!important;font-weight:500;cursor:pointer;text-align:center}.fb input{position:absolute;opacity:0;width:1px;height:1px}.wl{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px;align-items:center;border-top:1px solid var(--line);padding:6px 0}\n</style>",1)
R("<main><p>${esc(err)}</p></main>`","<main><p>${esc(err)}</p><button class=\"p\" style=\"width:100%\" onclick=\"location.reload()\">다시 불러오기</button></main>`")
i=s.index('<script');s=s[:i]+'<script src="boot.js"></script>'+s[i:]
s=s.replace('src="logo.png"','src="logo.png?2"');open('site/index.html','w').write(s)
subprocess.run(['npx','esbuild','src/boot.js','--bundle','--minify','--format=iife','--target=es2021','--outfile=site/boot.js','--log-level=error'],check=True)
shutil.copy('logo-clean.png','site/logo.png');shutil.copy('firestore.rules','site/../firestore.rules') if False else None
from PIL import Image
l=Image.open('logo-clean.png').convert('RGBA').resize((384,384),Image.LANCZOS);c=Image.new('RGB',(512,512),'white');c.paste(l,((512-l.width)//2,(512-l.height)//2),l);c.save('site/icon.png')
open('site/manifest.webmanifest','w').write('{"name":"도쿄젤라또","short_name":"도쿄젤라또","start_url":"./","scope":"./","display":"standalone","background_color":"#ffffff","theme_color":"#ffffff","icons":[{"src":"icon.png?2","sizes":"512x512","type":"image/png"}]}')
open('site/.nojekyll','w').close()
