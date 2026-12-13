"""Animated pin MP4: python3 tools/animate_pin.py <slug> [seconds]. Output pins/video/<slug>.mp4 (1000x1500, 2:3).
Zapier create_pin cannot upload video: the owner uploads the MP4 in Pinterest (Create > Pin) or via a Claude in Chrome task."""
import os, sys, subprocess, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import featured as F
slug = sys.argv[1]; sec = sys.argv[2] if len(sys.argv) > 2 else '7'
ph, sub = F.PIN[slug]; head, ic, tint = F.ART[slug]
cta = {'product-planner': 'Get the planner  →'}.get(slug, 'Read the free guide  →')
kick = 'RAMADAN WITH KIDS' if 'ramadan' in slug else 'ISLAMIC PARENTING'
html = F.page(slug, head, kick, ic, tint, True).replace('Read the free guide  →', cta)
css = '''<style>
@keyframes pop{from{transform:scale(.2);opacity:0}to{transform:scale(1);opacity:1}}
@keyframes rise{from{transform:translateY(80px);opacity:0}to{transform:none;opacity:1}}
@keyframes fade{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
@keyframes pulse{from{transform:translateX(-50%) scale(1)}to{transform:translateX(-50%) scale(1.07)}}
.blob{animation:pop .9s ease-out both}
.art{animation:rise 1s .35s ease-out both,bob 3s 1.4s ease-in-out infinite}
.txt{animation:fade 1s 1.3s ease-out both}
.cta{animation:fade 1s 2.4s both,pulse .9s 3.4s ease-in-out infinite alternate}
.foot{animation:fade 1s 2.8s both}
</style></head>'''
html = html.replace('</head>', css, 1)
d = tempfile.mkdtemp(); src = os.path.join(d, 'p.html'); open(src, 'w', encoding='utf-8').write(html)
out = os.path.abspath(f'pins/video/{slug}.mp4')
env = dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g']).decode().strip())
subprocess.run(['node', '.claude/skills/pinterest-viral-pins/animate.js', src, out, sec, '1000', '1500', '30'], check=True, env=env)
