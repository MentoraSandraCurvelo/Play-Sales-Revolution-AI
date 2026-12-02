import base64, re
root = '/home/user/Play-Sales-Revolution-AI/propuestas/'
src = open(root + 'eese/src-reunion-eese.html').read()
lines = src.split('\n')
i_main = src.index('<main class="deck">')
i_endmain = src.index('</main>')
head = src[:i_main]
script = src[src.index('<script>', i_endmain):]

T = '<span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™ · EESE 2027</span>'
def bar(t, tag=T, dark=False):
    return '<div class="bar"%s><h2>%s</h2>%s</div>' % (' style="background:#000"' if dark else '', t, tag)

extra_css = """
.vchart{width:100%;height:auto;display:block}
.vchart text{font:13px var(--body);fill:#5A5A5A}
.vchart .vlab{font:700 16px var(--display)}.vchart #vt1{fill:#C00000}.vchart #vt2{fill:#8B0000}.vchart #vt3{fill:#0A0A0A}
.vl{fill:none;stroke-width:4;stroke-linecap:round;stroke-dasharray:900;stroke-dashoffset:900;transition:stroke-dashoffset 1.8s cubic-bezier(.3,.7,.2,1)}
.on .vl{stroke-dashoffset:0}
.vl.v1{stroke:#C00000}.vl.v2{stroke:#8B0000;transition-delay:.25s}.vl.v3{stroke:#0A0A0A;transition-delay:.5s}
@media (prefers-reduced-motion:reduce){.vl{transition:none;stroke-dashoffset:0}}
.invx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:16px;padding:8px 28px 4px;align-items:stretch}
.ibig{background:var(--red);color:#fff;padding:22px;display:flex;flex-direction:column;justify-content:center;gap:4px}
.ibig .lab{font:700 13px var(--display);letter-spacing:2px;color:#FFD6D6}
.ibig .v{font:700 clamp(40px,5vw,62px) var(--display);line-height:1.05;font-variant-numeric:tabular-nums}
.ibig .iva{font:700 22px var(--display)}
.vtiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.vt{background:var(--coal2);border-top:4px solid var(--red);padding:14px 16px;display:grid;gap:4px;opacity:0;transform:translateY(12px);transition:opacity .5s ease,transform .5s ease}
.on .vt{opacity:1;transform:none}
.vt b{font:700 clamp(30px,3.4vw,44px) var(--display);color:#FF3B3B;line-height:1}
.vt span{font-size:17px;color:#E6E6E6}#negociacion td b{white-space:nowrap}.ibig .ivain{font-size:.42em;font-weight:700;white-space:nowrap}.ibig .v{font-size:clamp(34px,3.9vw,50px)!important;white-space:nowrap}.casc .row2 span.v small.iva2{display:inline!important;margin-left:6px;font-size:15px}.casc .row2{grid-template-columns:minmax(0,1fr) auto!important}.casc .row2 span.v{white-space:nowrap}.casc .iva2{display:inline;font:700 14px var(--display);color:inherit;opacity:.8}.vt b span{font:inherit;color:inherit}
.vt.hot{background:#2A0000}
.ichips{display:flex;flex-wrap:wrap;gap:8px;padding:12px 28px 0}
.ichips span{border:1px solid #444;color:#fff;padding:8px 12px;font:700 15px var(--display)}
@media (max-width:900px){.invx{grid-template-columns:minmax(0,1fr)}.vtiles{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
@media (prefers-reduced-motion:reduce){.vt{opacity:1;transform:none;transition:none}}
.me{display:flex;align-items:flex-end;gap:20px;margin:16px 0 8px}.me img{width:230px;height:290px;object-fit:cover;object-position:50% 20%;border-bottom:6px solid #C00000;box-shadow:0 18px 40px rgba(0,0,0,.5)}.me b{display:block;font:700 22px var(--display);color:#fff}.me span{display:block;font-size:16px;color:#CFCFCF}
.alert{background:#C00000!important;border:0!important;color:#FFFFFF!important;padding:16px 22px!important;font:700 20px var(--display)!important;letter-spacing:.2px;box-shadow:0 10px 24px rgba(192,0,0,.28);position:relative}
.dark .alert{background:#C00000!important;color:#FFFFFF!important}
.flow .st2.pain{background:#FFFFFF!important;border-top-color:#C00000!important;box-shadow:inset 0 0 0 2px #C00000}
.circ{background:#0E1622;border:1px solid #22324A;padding:16px;display:grid;gap:14px;color:#E8EEF6}
.chead{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;justify-content:space-between;font:700 14px var(--display);letter-spacing:1px}
.chead .cclock b{color:#4BE07A}
.chead .out{background:#C00000;color:#fff;padding:6px 12px;font:700 13px var(--display);letter-spacing:2px}
.ctrack{position:relative;padding:10px 0 4px}
.cline{position:absolute;left:8.33%;right:8.33%;top:46px;height:6px;background:#22324A;border-radius:3px;overflow:hidden}
.cline i{display:block;height:100%;width:0;background:linear-gradient(90deg,#C00000,#FF3B3B);transition:width .9s ease}
.ctoken{position:absolute;top:22px;left:8.33%;transform:translateX(-50%);font-size:34px;z-index:3;transition:left 1s cubic-bezier(.4,0,.2,1);filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))}
.cnodes{position:relative;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px;z-index:2}
.cnode{display:grid;justify-items:center;text-align:center;gap:6px}
.cnode .ic{width:72px;height:72px;border-radius:50%;display:grid;place-items:center;font-size:30px;background:#162233;border:3px solid #2E4260;transition:all .5s ease}
.cnode .nm{font:700 16px var(--display);color:#fff}
.cnode .who{font:700 13px var(--display);color:#FFB3B3;letter-spacing:.3px}.c360{margin:0;font-size:19px;color:#E8EEF6}.c360 b{color:#FF8A8A}
.cnode .st{font:700 13px var(--display);padding:4px 10px;border-radius:999px;background:#1B2A40;color:#8FA3BF;min-height:22px}
.cnode.on .ic{background:#C00000;border-color:#FF6B6B;box-shadow:0 0 0 6px rgba(192,0,0,.25)}
.cnode.done .ic{background:#13351F;border-color:#2BD46A}
.cnode.done .st{background:#13351F;color:#4BE07A}
.cnode.wait .st{background:#3A2C08;color:#FFC93A}
.cfeed{background:#0A111B;border:1px solid #22324A;padding:12px 14px;min-height:170px}
.cfeed .lab{display:block;font:700 13px var(--display);letter-spacing:2px;color:#FF6B6B;margin-bottom:8px}
.cfeed .ev{display:grid;grid-template-columns:70px minmax(0,1fr) auto;gap:10px;align-items:center;padding:8px 10px;margin-bottom:6px;background:#121C2B;border-left:4px solid #4BE07A;font-size:17px;animation:cin .5s ease}
.cfeed .ev.w{border-left-color:#FFC93A}
.cfeed .ev time{font:700 14px var(--display);color:#8FA3BF}
.cfeed .ev .ok{font:700 13px var(--display);background:#2BD46A;color:#0A0A0A;padding:4px 10px;border-radius:4px;white-space:nowrap}
.cfeed .ev .pend{font:700 13px var(--display);background:#FFC93A;color:#0A0A0A;padding:4px 10px;border-radius:4px;white-space:nowrap}
@keyframes cin{from{opacity:0;transform:translateY(-8px)}to{opacity:1;transform:none}}
.cba{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;font-size:18px;color:#BFD0E6}
.cba b{color:#FF8A8A}
@media (max-width:900px){.cnodes{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:16px}.cline,.ctoken{display:none}}
@media (prefers-reduced-motion:reduce){.ctoken,.cline i,.cnode .ic{transition:none}.cfeed .ev{animation:none}}
.s3{display:grid;grid-template-columns:250px minmax(0,1fr) 260px;gap:16px;align-items:stretch}
.s3 .lab{display:block;font:700 13px var(--display);letter-spacing:2px;color:#FF8A8A}
.s3ctl,.s3pay{background:#141414;border:1px solid #2A2A2A;padding:16px;display:grid;gap:10px;align-content:start}
.s3pm{display:flex;align-items:center;gap:10px}
.s3pm button{width:48px;height:48px;border:0;border-radius:50%;background:#C00000;color:#fff;font:700 26px var(--display);cursor:pointer;box-shadow:0 6px 16px rgba(192,0,0,.4);transition:transform .15s}
.s3pm button:hover{transform:scale(1.08)}
.s3pm button:disabled{opacity:.3;cursor:not-allowed;box-shadow:none}
.s3pm button:focus-visible{outline:3px solid #fff;outline-offset:2px}
.s3n{font:700 44px var(--display);color:#fff;min-width:80px;text-align:center}
.s3dots{display:flex;flex-wrap:wrap;gap:5px}
.s3dots i{width:12px;height:12px;border-radius:50%;background:#2A2A2A;transition:background .3s}
.s3dots i.on{background:#FF3B3B}.s3dots i.on.min{background:#C00000}
.s3reset{margin-top:6px;background:#fff;color:#0A0A0A;border:0;padding:10px 12px;font:700 15px var(--display);cursor:pointer}
.s3note{min-height:1.3em;font-size:15px;color:#FFC93A;margin:0}
.s3main{background:radial-gradient(ellipse at 50% 0%,#2A0000 0%,#0A0A0A 70%);border:1px solid #2A2A2A;padding:16px 20px;display:grid;gap:8px}
.s3tot{display:grid;gap:2px}.s3tot .ps{font:700 16px var(--display);color:#FFC93A}
.s3tot b{font:700 clamp(36px,4.2vw,54px) var(--display);color:#fff;font-variant-numeric:tabular-nums}
.s3tot .iv{font:700 20px var(--display);color:#FF8A8A}
.s3bars{height:300px;display:flex;align-items:flex-end;justify-content:space-around;border-bottom:2px solid #333;padding-top:20px}
.s3col{display:grid;justify-items:center;gap:8px}
.s3col .v{font:700 17px var(--display);color:#fff;margin-bottom:14px;white-space:nowrap}
.s3col small{font-size:14px;color:#CFCFCF;text-align:center;line-height:1.25;margin-top:6px}
.sb3{position:relative;width:70px;height:0;transition:height .7s cubic-bezier(.2,.7,.2,1);margin-right:14px}
.sb3::before{content:"";position:absolute;left:0;top:-14px;width:100%;height:14px;transform:skewX(-45deg);transform-origin:bottom left}
.sb3::after{content:"";position:absolute;right:-14px;top:0;width:14px;height:100%;transform:skewY(-45deg);transform-origin:bottom left}
.sb3.fix{background:linear-gradient(90deg,#4A4A4A,#2A2A2A)}.sb3.fix::before{background:#6A6A6A}.sb3.fix::after{background:#1A1A1A}
.sb3.var{background:linear-gradient(90deg,#FF3B3B,#B00000)}.sb3.var::before{background:#FF7A7A}.sb3.var::after{background:#7A0000}
.sb3.ses{background:linear-gradient(90deg,#FFC93A,#C99300)}.sb3.ses::before{background:#FFDA70}.sb3.ses::after{background:#8A6400}
.s3ring{--p:50;width:170px;height:170px;border-radius:50%;margin:6px auto;background:conic-gradient(#FF3B3B calc(var(--p)*1%),#5A6B85 0);display:grid;place-items:center;transition:background .5s}
.s3ring>div{width:118px;height:118px;border-radius:50%;background:#141414;display:grid;place-items:center;align-content:center}
.s3ring b{font:700 34px var(--display);color:#fff}.s3ring span{font-size:14px;color:#CFCFCF}
.s3row{display:grid;grid-template-columns:12px minmax(0,1fr);gap:4px 8px;align-items:center;font-size:15px;color:#CFCFCF}
.s3row i{width:12px;height:12px;border-radius:2px}
.s3row b{grid-column:2;font:700 18px var(--display);color:#fff;font-variant-numeric:tabular-nums}
@media (max-width:1000px){.s3{grid-template-columns:minmax(0,1fr)}}
@media (prefers-reduced-motion:reduce){.sb3,.s3ring{transition:none}}
.cover .pre{font:400 clamp(20px,2.2vw,26px) var(--body);color:#BDBDBD;margin:18px 0 0;letter-spacing:.3px}
.cover h1.hx{font:700 clamp(64px,8.4vw,116px) var(--display)!important;line-height:.95!important;letter-spacing:-2px;color:#fff;margin:6px 0 0}
.cover h1.hx span{color:#C00000}
.cover .meta2{font-size:19px;color:#9A9A9A;margin-top:18px}.cover .meta2 b{color:#fff;font-weight:700}.cover .meta2 i{color:#C00000;font-style:normal;margin:0 4px}
.ags{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.ag{position:relative;overflow:hidden;background:linear-gradient(160deg,#1C1C1C 0%,#0F0F0F 100%);border:1px solid #2A2A2A;border-top:4px solid #C00000;padding:18px 18px 16px;display:grid;gap:8px;opacity:0;transform:translateY(18px) scale(.98);transition:opacity .6s ease,transform .6s ease,box-shadow .3s ease,border-color .3s}
.on .ag{opacity:1;transform:none}
.ag:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(192,0,0,.25);border-color:#C00000}
.ag::after{content:"";position:absolute;right:-40px;top:-40px;width:140px;height:140px;border-radius:50%;background:radial-gradient(circle,rgba(192,0,0,.35),transparent 70%)}
.agtop{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:1}
.agic{width:58px;height:58px;border-radius:14px;display:grid;place-items:center;font-size:30px;background:#2A0000;border:1px solid #5A0000;animation:agp 3s ease-in-out infinite}
.ag:nth-child(2) .agic{animation-delay:.5s}.ag:nth-child(3) .agic{animation-delay:1s}.ag:nth-child(4) .agic{animation-delay:1.5s}.ag:nth-child(5) .agic{animation-delay:2s}.ag:nth-child(6) .agic{animation-delay:2.5s}
@keyframes agp{50%{box-shadow:0 0 0 8px rgba(192,0,0,.18)}}@keyframes blink{50%{opacity:.25}}
.agn{font:700 14px var(--display);padding:5px 10px;border-radius:999px;letter-spacing:1px}
.agn.n2{background:#C00000;color:#fff}.agn.n1{background:#fff;color:#0A0A0A}
.agno{position:absolute;right:16px;bottom:8px;font:700 54px var(--display);color:rgba(255,255,255,.06);line-height:1}
.ag h3{font:700 21px var(--display);color:#fff;margin:4px 0 0}
.ag p{font-size:17px;color:#CFCFCF;margin:0;line-height:1.4}
.agtag{justify-self:start;font:700 13px var(--display);color:#FF8A8A;letter-spacing:1px;text-transform:uppercase}
.aglg{display:flex;flex-wrap:wrap;gap:10px 22px;align-items:center;margin-top:6px;font-size:16px;color:#CFCFCF}
.aglg .live{display:flex;align-items:center;gap:8px;color:#fff;font-weight:700}
.aglg .live i{width:10px;height:10px;border-radius:50%;background:#FF3B3B;animation:blink 1.2s infinite}
@media (max-width:900px){.ags{grid-template-columns:minmax(0,1fr)}}
@media (prefers-reduced-motion:reduce){.ag{opacity:1;transform:none;transition:none}.agic,.aglg .live i{animation:none}}
.pmap{display:grid;gap:18px}
.pdir{display:flex;align-items:center;gap:16px;background:#0A0A0A;color:#fff;padding:14px 20px;border-left:8px solid #C00000}
.pdir b{display:block;font:700 26px var(--display)}.pdir span{font-size:17px;color:#CFCFCF}
.pareas{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.parea{background:#fff;border:1px solid #E4E4E7;border-top:6px solid #C00000;padding:18px;display:grid;justify-items:center;text-align:center;gap:6px}
.ppl{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;min-height:120px;align-content:center}
.pp{display:inline-block;width:46px;height:66px;opacity:0;transform:translateY(14px) scale(.8)}
.on .pp{animation:ppin .5s cubic-bezier(.2,.8,.2,1) forwards}
@keyframes ppin{to{opacity:1;transform:none}}
.pp svg{width:100%;height:100%;display:block}
.pp.r svg{fill:#C00000}.pp.d svg{fill:#fff}.pp.k svg{fill:#0A0A0A}
.pp.k{position:relative}.pp.k::after{content:"★";position:absolute;top:-14px;right:-8px;font-size:18px;color:#C00000}
.pp.big{width:46px;height:64px}
.pn{font:700 56px var(--display);color:#0A0A0A;line-height:1}
.pa{font:700 20px var(--display);color:#0A0A0A}
.parea small{font-size:16px;color:#4A4A4A}.kk{color:#C00000}
@media (max-width:900px){.pareas{grid-template-columns:minmax(0,1fr)}}
@media (prefers-reduced-motion:reduce){.pp{opacity:1;transform:none;animation:none!important}}
.agic .ico{width:30px;height:30px;color:#fff}
.cnode .ic .ico{width:32px;height:32px;color:#fff}
.ctoken{font-size:0!important;top:-6px!important}
.ctoken .bot{width:46px;height:46px;display:block;animation:bob 1.2s ease-in-out infinite;filter:drop-shadow(0 6px 10px rgba(0,0,0,.6))}
@keyframes bob{50%{transform:translateY(-5px) rotate(-4deg)}}
.cnode.on .ic{animation:work .8s ease-in-out infinite}
@keyframes work{50%{transform:scale(1.08)}}
@media (prefers-reduced-motion:reduce){.ctoken .bot,.cnode.on .ic{animation:none}}
.closer{display:grid;align-content:center;gap:22px;padding:10px 6px}
.closer .cq{font:700 clamp(30px,3.6vw,46px) var(--display);line-height:1.15;color:#fff;margin:0}
.closer .cq span{color:#C00000}
.closer .cs{font-size:22px;color:#CFCFCF;margin:0}
.closer .cc{display:grid;gap:6px;font-size:18px;color:#BDBDBD;border-left:4px solid #C00000;padding-left:14px}
.closer .cc b{color:#fff}
.strip b span{font:inherit!important;color:inherit!important;display:inline!important}.anx{min-height:420px;display:grid;align-content:center;gap:12px;padding:40px}.anx .lab{font:700 16px var(--display);letter-spacing:6px;color:#FF6B6B}.anx h2{font:700 clamp(44px,6vw,80px) var(--display);color:#fff;margin:0}.anx p{font-size:20px;color:#BDBDBD;margin:0}
.flow{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;counter-reset:f}
.flow .st2{position:relative;background:#fff;border:1px solid var(--line);border-top:5px solid var(--ink);padding:12px 12px 14px;opacity:0;transform:translateY(10px);transition:opacity .5s ease,transform .5s ease}
.on .flow .st2{opacity:1;transform:none}
.flow .st2 b{display:block;font:700 17px var(--display);margin-bottom:4px}
.flow .st2 p{font-size:16px;color:var(--fg2);line-height:1.35}
.flow .st2 .n2{font:700 13px var(--display);color:var(--red);letter-spacing:1px}
.flow .st2.pain{border-top-color:var(--red);background:var(--red-tint)}
.flow .st2 .dolor{display:block;margin-top:8px;font-size:15px;color:var(--red-deep);font-weight:700}
.pains{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.pains div{background:var(--panel);border:1px solid var(--line);border-left:5px solid var(--red);padding:10px 14px}
.pains b{display:block;font:700 17px var(--display)}
.pains span{font-size:16px;color:var(--fg2)}
.pains em{display:block;font-style:normal;margin-top:6px;font-size:15px;color:var(--red-deep);font-weight:700}
.casc{display:grid;gap:8px}
.casc .row2{display:grid;grid-template-columns:minmax(0,1fr) 220px;align-items:center;gap:12px;padding:12px 16px;border:1px solid var(--line);background:#fff;opacity:0;transform:translateX(-14px);transition:opacity .5s ease,transform .5s ease}
.on .casc .row2{opacity:1;transform:none}
.casc .row2 b{font:700 18px var(--display)}
.casc .row2 span.v{font:700 24px var(--display);text-align:right;color:var(--ink)}
.casc .row2.top{background:var(--ink);color:#fff}.casc .row2.top span.v{color:#fff;font-size:30px}
.casc .row2.red span.v{color:var(--red)}
.casc .row2 small{display:block;font-size:15px;color:var(--muted);font-weight:400}
.casc .row2.top small{color:#CFCFCF}
.sim{display:grid;grid-template-columns:260px minmax(0,1fr);gap:16px;align-items:start}
.sim .ctl{background:var(--ink);color:#fff;padding:16px;display:grid;gap:10px}
.sim .ctl .lab{font:700 13px var(--display);letter-spacing:2px;color:#FF8A8A}
.sim .ctl .pm{display:flex;align-items:center;gap:10px}
.sim .ctl button{width:44px;height:44px;font:700 24px var(--display);background:var(--red);color:#fff;border:0;cursor:pointer}
.sim .ctl button:disabled{opacity:.35;cursor:not-allowed}
.sim .ctl button:focus-visible{outline:3px solid #fff;outline-offset:2px}
.sim .ctl .num{font:700 44px var(--display);min-width:60px;text-align:center}
.sim .ctl p{font-size:15px;color:#D6D6D6}
.sim .ctl .reset{width:auto;height:auto;padding:8px 12px;font:700 14px var(--display);background:#fff;color:var(--ink)}
.sim .note2{font-size:16px;color:var(--red-deep);font-weight:700;min-height:1.4em}
@media (max-width:900px){.flow{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.pains{grid-template-columns:minmax(0,1fr)}.sim{grid-template-columns:minmax(0,1fr)}.casc .row2{grid-template-columns:minmax(0,1fr)}.casc .row2 span.v{text-align:left}}
@media (prefers-reduced-motion:reduce){.flow .st2,.casc .row2{opacity:1;transform:none;transition:none}}
"""
head = head.replace('</style>', extra_css + '</style>', 1)
head = re.sub(r'<title>.*?</title>', '<title>Propuesta EESE × IAM™ Intelligence</title>', head)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Propuesta IAM™ Intelligence para EESE Ingeniería S.A.S.: 11 participantes, 3 áreas, 4 pruebas de concepto en vivo, gobernanza por capas e inversión.">', head)

def section(cls, inner, extra=''):
    return '<section class="slide %s"%s>\n%s\n  <span class="pageno"></span>\n</section>\n' % (cls, extra, inner)

S = []
# 1 Portada
S.append(section('dark', '''  <div class="cover">
    <div>
      <div class="logo-row">
        <img class="glob" src="{{GLOBITO}}" alt="Globito IAM™">
        <span class="wm">IAM<sup>™</sup></span>
        <span style="font-size:34px;color:#8A8A8A">×</span>
        <span style="display:flex;align-items:center"><img src="{{EESE}}" alt="EESE Ingeniería" style="height:60px;width:auto;display:block"></span>
      </div>
      <p class="spaced">Intelligence · IA empresarial por roles</p>
      <div class="redline"></div>
      <p class="pre">Programa de Inteligencia Artificial Empresarial para</p>
      <h1 class="hx">EESE <span>Ingeniería</span></h1>
      <p class="meta2"><b>11</b> participantes <i>·</i> <b>3</b> áreas <i>·</i> sesiones <b>ilimitadas</b> <i>·</i> enero a marzo de 2027</p>
      <div class="chips"><span>Diseño estructural</span><span>Administrativa y financiera</span><span>Gestión documental</span></div>
    </div>
    <div class="lines" aria-label="Líneas IAM™">
      <div><b>IAM™ Influence</b><span>Marca profesional</span></div>
      <div><b>IAM™ Social</b><span>Social Selling B2B</span></div>
      <div><b>IAM™ Ambassadors</b><span>Embajadores de marca</span></div>
      <div class="on"><b>IAM™ Intelligence ◀</b><span>IA empresarial</span></div>
      <div><b>IAM™ Commercial</b><span>Dirección comercial</span></div>
    </div>
  </div>
  <p class="sign">Sandra Curvelo · Founder &amp; CSO, IAM™ · Preparada para Jaime Arturo, Karen y el equipo de EESE Ingeniería S.A.S. · Diciembre 2026</p>''', ' aria-label="Portada"'))

# 2 Momento
S.append(section('reveal', '  ' + bar('Por qué ahora para EESE') + '''
  <div class="body">
    <p class="callout">EESE ya domina el cálculo. La oportunidad está en <b>todo lo que lo rodea</b>.</p>
    <div class="cards c3">
      <div class="card"><h3>Proyectos más grandes y más exigentes</h3><p>Torres, naves, estadios y clientes internacionales, con correos y versiones que llegan por varios frentes y en otros idiomas.</p></div>
      <div class="card"><h3>Un criterio que debe quedar escrito</h3><p>Lo que sabe el director no está todo en los libros. Documentarlo es la forma de que el equipo crezca sin depender de una sola persona.</p></div>
      <div class="card"><h3>Un momento natural para arrancar</h3><p>Diciembre con la dirección, mientras el equipo cierra entregas, y enero con todos, sin frenar la operación.</p></div>
    </div>
    <p class="alert">⭕ La IA no calcula ni firma una estructura: eso sigue siendo criterio y responsabilidad del ingeniero. Lo que hace es liberar las horas del equipo para la ingeniería.</p>
    <p class="src">Fuentes: eeseingenieria.com, consultado el 1 de diciembre de 2026 · Reunión IAM™ con EESE Ingeniería, 1 de diciembre de 2026.</p>
  </div>'''))

# 3 Qué es
S.append(section('reveal', '  ' + bar('IAM Intelligence™: qué es y qué instala en EESE') + '''
  <div class="body">
    <p class="callout">No es un curso: <b>es un sistema de trabajo con agentes, gobierno y medición</b>, construido 1 a 1.</p>
    <div class="cards c4">
      <div class="card"><h3>Agentes por área</h3><p>Cada área construye sus agentes sobre sus propios correos, planos, documentos y formatos.</p></div>
      <div class="card" style="border-top-color:#0A0A0A"><h3>Gobernanza desde el día 1</h3><p>Semáforo de datos, herramientas aprobadas y aprobación humana en cada agente.</p></div>
      <div class="card" style="border-top-color:#8B0000"><h3>Conocimiento capturado</h3><p>El criterio del director queda documentado en una base de conocimiento de la firma.</p></div>
      <div class="card" style="border-top-color:#6B6B6B"><h3>Medición continua</h3><p>Índice IAE™ semanal: adopción, horas recuperadas y calidad por área.</p></div>
    </div>
    <div class="strip">
      <div><b data-count="11">11</b><span>participantes</span></div>
      <div><b data-count="3">3</b><span>áreas</span></div>
      <div><b>≈<span data-count="110">110</span></b><span>sesiones en total</span></div>
      <div><b data-count="4">4</b><span>pruebas de concepto</span></div>
      <div><b data-count="6">6</b><span>agentes priorizados</span></div>
      <div><b data-count="2">2</b><span>meses</span></div>
    </div>
  </div>'''))

# 4 DIAL
S.append(section('dark reveal', '  ' + bar('Metodología propia: Método DIAL-3R™', '<span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™</span>', True) + '''
  <div class="body">
    <div><span class="wm" style="font-size:clamp(56px,7vw,92px)">DIAL-3R<sup>™</sup></span><p style="color:#D6D6D6;margin-top:6px">El método que instala la competencia · El ciclo que la vuelve ventaja permanente</p></div>
    <div class="dial">
      <div class="col"><span class="L">D</span><div class="box"><b>DIAGNOSTICAR</b><p>Sesión individual con cada persona: tareas, frecuencia y minutos actuales. Línea base del proceso.</p></div></div>
      <div class="col"><span class="L">I</span><div class="box"><b>INSTRUIR</b><p>Sesión por área: de la IA generativa a la agéntica, diseño de agentes y política de uso.</p></div></div>
      <div class="col"><span class="L">A</span><div class="box"><b>APLICAR</b><p>Mentoría individual ilimitada: cada persona construye su agente con sus documentos reales.</p></div></div>
      <div class="col"><span class="L">L</span><div class="box"><b>LIBERAR</b><p>El agente opera en el proceso, con aprobación humana, registrado y medido en el IAE™.</p></div></div>
    </div>
    <div class="cycle"><span class="t">CICLO 3R™ →</span><span>⭕ <b>RUTINA</b>, convierte el aprendizaje en hábito diario por rol</span><span>⭕ <b>RESULTADO</b>, mide el impacto de cada agente frente a la línea base</span><span>⭕ <b>REPETICIÓN</b>, itera y mejora con cada ciclo de uso</span></div>
  </div>'''))

# 5 Participantes (pictogramas)
S.append(section('reveal anim', '  ' + bar('Quiénes participan: 11 personas, 3 áreas') + """
  <div class="body">
    <div class="pmap">
      <div class="pdir">
        <span class="pp big d" style="animation-delay:0s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span>
        <div><b>Jaime Arturo</b><span>Director · su criterio se vuelve base de conocimiento</span></div>
      </div>
      <div class="pareas">
        <div class="parea"><div class="ppl"><span class="pp r" style="animation-delay:0.20s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span><span class="pp r" style="animation-delay:0.28s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span><span class="pp r" style="animation-delay:0.36s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span><span class="pp r" style="animation-delay:0.44s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span><span class="pp r" style="animation-delay:0.52s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span><span class="pp r" style="animation-delay:0.60s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span></div><b class="pn">6</b><span class="pa">Diseño estructural</span><small>Ingenieros y digitadores</small></div>
        <div class="parea"><div class="ppl"><span class="pp k" style="animation-delay:0.68s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span><span class="pp r" style="animation-delay:0.76s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span><span class="pp r" style="animation-delay:0.84s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span></div><b class="pn">3</b><span class="pa">Administrativa y financiera</span><small><span class="kk">★</span> Karen, sponsor del programa</small></div>
        <div class="parea"><div class="ppl"><span class="pp r" style="animation-delay:0.92s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span><span class="pp r" style="animation-delay:1.00s"><svg viewBox="0 0 40 56" aria-hidden="true"><circle cx="20" cy="12" r="10"/><path d="M2 56v-14c0-10 8-18 18-18s18 8 18 18v14z"/></svg></span></div><b class="pn">2</b><span class="pa">Gestión documental</span><small>Archivo y conocimiento</small></div>
      </div>
    </div>
    <p class="src">Fuente: reunión con EESE Ingeniería, 1 de diciembre de 2026. Nombres y cargos se confirman en la reunión de alineación.</p>
  </div>""", ' id="participantes"'))

# 6 Circuito en vivo (reemplaza el proceso en texto)
S.append(section('reveal', '  ' + bar('Visión 360 en vivo: del correo del cliente al acta de arranque') + """
  <div class="body">
    <div class="circ" id="circ">
      <div class="chead"><span><span class="dotlive"></span> AGENTE ADMINISTRATIVO EN EJECUCIÓN</span><span class="cclock">Circuito: <b id="cc_t">0 pasos</b></span><span style="display:flex;gap:8px;align-items:center"><button type="button" class="lpause" id="cc_pause" aria-pressed="false">⏸ Pausar</button><span class="out">DATOS SIMULADOS</span></span></div>
      <p class="c360">El agente conecta el circuito completo. <b>Cada persona interviene solo en su parte.</b></p>
      <div class="ctrack">
        <div class="cline"><i id="cc_fill"></i></div>
        <div class="ctoken" id="cc_tok"><svg class="bot" viewBox="0 0 48 48" aria-hidden="true"><line x1="24" y1="4" x2="24" y2="10" stroke="#fff" stroke-width="2.5"/><circle cx="24" cy="4" r="3" fill="#FF3B3B"/><rect x="10" y="10" width="28" height="22" rx="8" fill="#fff"/><rect x="15" y="16" width="18" height="9" rx="4.5" fill="#0A0A0A"/><circle cx="20" cy="20.5" r="2" fill="#4BE07A"/><circle cx="28" cy="20.5" r="2" fill="#4BE07A"/><rect x="16" y="33" width="16" height="11" rx="4" fill="#C00000"/></svg></div>
        <div class="cnodes" id="cc_nodes"></div>
      </div>
      <div class="cfeed"><span class="lab">LO QUE HACE EL AGENTE</span><div id="cc_feed"></div></div>
      <div class="cba"><span>Antes: 1 a 2 días y varias personas</span><b>Con el agente: el mismo día, con la firma de Karen</b></div>
    </div>
    <p class="src">Circuito descrito por Jaime Arturo en la reunión del 1 de diciembre de 2026. Cliente, proyecto y horas simulados.</p>
  </div>""", ' id="proceso"'))

# 6b Conocimiento del director
S.append(section('dark reveal', '  ' + bar('El criterio de 38 años, convertido en sistema para el equipo', '<span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™ · EESE 2027</span>', True) + '''
  <div class="body">
    <p style="color:#E6E6E6;font-size:22px">Hay respuestas que no están en ningún libro: están en décadas de proyectos, informes y decisiones. El programa las documenta para que el equipo las use todos los días, <b style="color:#fff">y quedan en EESE.</b></p>
    <div class="strip" style="grid-template-columns:repeat(4,minmax(0,1fr))">
      <div><b data-count="38">38</b><span>años de ejercicio del director</span></div>
      <div><b>500+</b><span>proyectos diseñados</span></div>
      <div><b>2 TB</b><span>de biblioteca técnica</span></div>
      <div><b data-count="1">1</b><span>base de conocimiento de la firma</span></div>
    </div>
    <div class="cards c4">
      <div class="card"><h3 style="color:#C00000">Qué se captura</h3><p>Criterios de diseño, informes modelo, ofertas especiales y las respuestas a las consultas que más se repiten.</p></div>
      <div class="card"><h3 style="color:#C00000">De dónde sale</h3><p>Sesiones con la dirección desde diciembre, el archivo ordenado por logros y las reuniones grabadas con aviso.</p></div>
      <div class="card"><h3 style="color:#C00000">Cómo lo usa el equipo</h3><p>Un asistente que responde con el criterio de EESE, cita el proyecto o la norma de origen y escala al director lo que no sabe.</p></div>
      <div class="card"><h3 style="color:#C00000">Para quién queda</h3><p>Es propiedad de EESE y la base para formar a cada ingeniero nuevo que llegue a la firma.</p></div>
    </div>
    <p class="src" style="color:#BDBDBD">Fuente: reunión IAM™ con EESE Ingeniería, 1 de diciembre de 2026.</p>
  </div>''', ' id="criterio"'))

# 7 Agentes priorizados
S.append(section('dark reveal', '  ' + bar('6 agentes priorizados para EESE', '<span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™ · EESE 2027</span>', True) + '''
  <div class="body">
    <div class="ags">
      <div class="ag" style="transition-delay:0.05s"><div class="agtop"><span class="agic"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20L20 4M7 17l2 2M10 14l2 2M13 11l2 2M16 8l2 2"/><path d="M3 21h5M3 16v5"/></svg></span><span class="agn n2">N2</span></div><span class="agno">01</span><h3>Ofertas con el criterio del director</h3><p>Arma la oferta con sus ofertas modelo. Él ajusta el valor y firma.</p><span class="agtag">Prueba 1</span></div>
      <div class="ag" style="transition-delay:0.13s"><div class="agtop"><span class="agic"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 21V8l7-5 7 5v13"/><path d="M9 21v-5h6v5M9 11h2M13 11h2"/></svg></span><span class="agn n2">N2</span></div><span class="agno">02</span><h3>Proyectos y revisión NSR-10</h3><p>Vigila las versiones de arquitectura y aplica la lista de chequeo.</p><span class="agtag">Prueba 2</span></div>
      <div class="ag" style="transition-delay:0.21s"><div class="agtop"><span class="agic"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21M8 10.5h5"/></svg></span><span class="agn n2">N2</span></div><span class="agno">03</span><h3>Patología y vulnerabilidad</h3><p>De las notas y fotos de campo al borrador del informe.</p><span class="agtag">Prueba 3</span></div>
      <div class="ag" style="transition-delay:0.29s"><div class="agtop"><span class="agic"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6h18v12H3z"/><path d="M3 7l9 6 9-6"/></svg></span><span class="agn n2">N2</span></div><span class="agno">04</span><h3>Rutina administrativa</h3><p>Del correo de aceptación al arranque, en el idioma del cliente.</p><span class="agtag">Prueba 4</span></div>
      <div class="ag" style="transition-delay:0.37s"><div class="agtop"><span class="agic"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8 21h8"/></svg></span><span class="agn n1">N1</span></div><span class="agno">05</span><h3>Actas de reunión</h3><p>Con aviso, envía compromisos y fechas al cerrar cada reunión.</p><span class="agtag">Administrativa</span></div>
      <div class="ag" style="transition-delay:0.45s"><div class="agtop"><span class="agic"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h4v16H4zM10 4h4v16h-4z"/><path d="M16 5l3.5-1 2.5 15-3.5 1z"/></svg></span><span class="agn n1">N1</span></div><span class="agno">06</span><h3>Archivo y base de conocimiento</h3><p>Ordena el archivo por logros y documenta el criterio del director.</p><span class="agtag">Gestión documental</span></div>
    </div>
    <div class="aglg"><span><b class="agn n2">N2</b> Propone y una persona aprueba</span><span><b class="agn n1">N1</b> Asiste, la persona revisa todo</span><span class="live"><i></i> 4 de ellos se ven en vivo en las pruebas de concepto</span></div>
  </div>''', ' id="agentes"'))

# 8 PoC live (from EESE deck)
S.append(section('reveal', '  ' + bar('4 pruebas de concepto en vivo · agentes trabajando para EESE') + '''
  <div class="body">
    <div class="tabs" role="tablist" aria-label="Pruebas de concepto" id="poctabs"></div>
    <div id="pocpanels"></div>
    <p class="src">Datos simulados con la estructura típica de una firma de ingeniería estructural. Clientes, proyectos, nombres y cifras son ficticios. La IA propone y el ingeniero revisa y firma. Los tiempos de antes y después se miden con la línea base de enero.</p>
    <p class="alert">⭕ Los agentes trabajan solo con las normas, los informes y los criterios de EESE, citan la fuente de cada dato y no se salen de esos parámetros. El ingeniero firma.</p>
  </div>'''))

# 9 Gobernanza
S.append(section('reveal', '  ' + bar('Plan de gobernanza de la IA: desde el día 1, por capas') + '''
  <div class="body">
    <p class="callout">La gobernanza <b>arranca la semana 1</b> y crece con la adopción.</p>
    <div class="levels">
      <div class="l1"><b>N1</b><h3>Asiste</h3><p>Prepara borradores, resúmenes y actas. La persona revisa todo antes de usarlo.</p></div>
      <div class="l2"><b>N2</b><h3>Propone</h3><p>Ejecuta el flujo completo y deja la propuesta lista. Una persona aprueba antes de que salga.</p></div>
      <div class="l3"><b>N3</b><h3>Ejecuta</h3><p>Actúa solo en tareas de bajo riesgo con revisión por muestreo. Solo después del piloto.</p></div>
    </div>
    <div class="cards c4">
      <div class="card"><h3>Capa 0 · Semana 1</h3><p><b>Semáforo de datos</b>: qué información se usa libre, cuál solo en la herramienta empresarial y cuál nunca.</p></div>
      <div class="card"><h3>Capa 1 · Semanas 1 y 2</h3><p><b>Herramientas en uso</b>: inventario de las IA que usa cada persona y reglas de uso por herramienta.</p></div>
      <div class="card"><h3>Capa 2 · Semanas 2 a 6</h3><p><b>Registro de agentes</b>: dueño, datos, nivel de autonomía y punto de aprobación humana.</p></div>
      <div class="card"><h3>Capa 3 · Semanas 4 a 9</h3><p><b>Medición y comité</b>: tablero IAE™, alertas de uso y comité mensual liderado por la sponsor.</p></div>
    </div>
    <p class="alert">⭕ Toda decisión técnica, financiera o legal la firma una persona. Los agentes trabajan con fuentes de EESE y citan cada dato: así se evita que la IA invente.</p>
    <p class="src">Marcos de referencia: ISO/IEC 42001:2023, NIST AI RMF 1.0 (2023), CONPES 4144 de 2025 y Ley 1581 de 2012. IAM™ adapta su lógica a EESE; no es una certificación.</p>
  </div>'''))

# 10 Cronograma
S.append(section('reveal anim', '  ' + bar('Cronograma 2 meses · Mapa de calor por actividad') + '''
  <div class="body">
    <div class="legend"><span><i class="v0"></i>Sin actividad</span><span><i class="v1"></i>Baja</span><span><i class="v2"></i>Media</span><span><i class="v3"></i>Alta</span><span><i class="v4"></i>Pico / cierre</span><span><i class="vg"></i>Opcional, cortesía</span></div>
    <div class="scroll">
      <table class="heat" id="crono"><thead><tr><th style="text-align:left;padding-left:10px">Actividad</th></tr></thead><tbody></tbody>
      <tfoot><tr><td></td><td colspan="2" class="ph3">DICIEMBRE · CORTESÍA, NO CUENTA EN EL PLAZO</td><td colspan="9" class="ph2">2 MESES OFICIALES · 16 DE ENERO AL 16 DE MARZO DE 2027</td><td class="ph1">CIERRE FASE 1</td></tr></tfoot></table>
    </div>
    <p class="src">Las sesiones de la dirección se concentran en diciembre y enero. Columnas = semana que inicia ese lunes. En diciembre se hace el kickoff y se trabaja con la dirección; las sesiones quedan abiertas para quien quiera adelantar, sin contar en el plazo. El conteo oficial de 2 meses va del 16 de enero al 16 de marzo. Del 17 al 31 de marzo, estabilización de procesos sin costo y cierre de la fase 1.</p>
  </div>'''))


# 10b Fase 2 enunciada
S.append(section('dark reveal', '  ' + bar('¿Qué pasa después del cierre? Fase 2 · Hiperconectividad', '<span class="tag"><img src="{{GLOBITO}}" alt="">Opcional · no incluida en esta inversión</span>', True) + """
  <div class="body" style="justify-content:center;gap:22px">
    <p style="color:#E6E6E6;font-size:22px">Con los procesos ya rediseñados y medidos en la fase 1, la fase 2 los conecta entre sí y con los sistemas de EESE. <b style="color:#fff">Es opcional</b> y se decide al cierre de la fase 1, con los resultados en la mano.</p>
    <div class="cards c3">
      <div class="card"><h3 style="color:#C00000">Conectar</h3><p>Los agentes y tableros de cada persona se conectan con el software, el correo y la contabilidad de la firma.</p></div>
      <div class="card"><h3 style="color:#C00000">Escalar</h3><p>Más procesos con IA, nuevos agentes y mayor autonomía donde el riesgo lo permite.</p></div>
      <div class="card"><h3 style="color:#C00000">Consolidar</h3><p>La gobernanza de la IA pasa de plan a política formal de la firma.</p></div>
    </div>
    <p class="roi" style="margin:0"><b>Duración estimada:</b> de 6 a 12 meses. Alcance e inversión se definen al cierre de la fase 1.</p>
  </div>"""))

# 11 Bolsa & 12 Macroprocesos: reuse from EESE deck
eb = src[i_main:i_endmain]
m = re.search(r'<section class="slide dark reveal" id="bolsa">.*?</section>', eb, re.S).group(0)
m = m.replace('Índice de actividad de IA de EESE · en vivo', 'Tablero IAE™ EESE · en vivo')
S.append(m + '\n')
m2 = re.search(r'<section class="slide reveal anim">\s*<div class="bar"><h2>Semaforización.*?</section>', eb, re.S).group(0)
S.append(m2 + '\n')


# 13b Proyección en horas (sin salarios)
S.append(section('reveal anim', '  ' + bar('Las horas que vuelven a la ingeniería', '<span class="tag"><img src="{{GLOBITO}}" alt="">Proyección simulada</span>') + '''
  <div class="body">
    <p class="callout"><b>120 h por semana</b> · <b>3 personas</b> de tiempo completo · <b>6.240 h al año</b></p>
    <div class="cards c2" style="align-items:center">
      <div style="display:grid;gap:12px">
        <h3 style="font-family:var(--display);font-size:22px">Horas por semana, por área</h3>
        <div class="hb"><span>Diseño estructural · 6 personas</span><div class="t"><i style="--w:100%"></i></div><b style="white-space:nowrap">60 h</b></div>
        <div class="hb"><span>Administrativa y financiera · 3</span><div class="t"><i style="--w:45%"></i></div><b style="white-space:nowrap">27 h</b></div>
        <div class="hb"><span>Gestión documental · 2</span><div class="t"><i style="--w:30%"></i></div><b style="white-space:nowrap">18 h</b></div>
        <div class="hb"><span>Dirección · 1</span><div class="t"><i style="--w:25%"></i></div><b style="white-space:nowrap">15 h</b></div>
      </div>
      <div style="display:grid;gap:12px">
        <div class="card k"><span class="big" style="font-size:clamp(34px,3.8vw,48px)">6.240 h</span><p><b>al año</b> que vuelven a diseño, revisión y clientes</p></div>
        <div class="card k"><span class="big" style="font-size:clamp(34px,3.8vw,48px)">3</span><p><b>personas</b> de tiempo completo cada semana, sin contratar</p></div>
        <div class="card"><h3>El valor en pesos</h3><p>Se calcula en la semana 1 con el costo hora real que entregue Karen, y se reporta cada semana en el tablero IAE™.</p></div>
      </div>
    </div>
    <p class="src">120 h ÷ 40 h (8 horas × 5 días) = 3 personas · × 52 semanas = 6.240 h. Proyección simulada; la confirma la línea base de enero.</p>
  </div>''', ' id="proyeccion"'))

# 14 Inversión
S.append(section('dark reveal', '''  <div style="padding:26px 28px 6px"><h2 style="font-family:var(--display);font-weight:700;font-size:clamp(36px,4.4vw,54px)">La Inversión</h2><p style="color:#CFCFCF;margin-top:4px">Kickoff en diciembre · 16 de enero al 16 de marzo de 2027</p></div>
  <div class="invx">
    <div class="ibig"><span class="lab">PROGRAMA IAM INTELLIGENCE™</span><span class="v">$<span data-count="33800000">33.800.000</span><span class="ivain"> + IVA</span></span></div>
    <div class="vtiles">
      <div class="vt" style="transition-delay:.1s"><b>≈<span data-count="110">110</span></b><span>sesiones en total, ilimitadas</span></div>
      <div class="vt" style="transition-delay:.2s"><b data-count="4">4</b><span>pruebas de concepto en vivo</span></div>
      <div class="vt" style="transition-delay:.3s"><b data-count="6">6</b><span>agentes con dueño y reglas</span></div>
      <div class="vt" style="transition-delay:.4s"><b data-count="1">1</b><span>base de conocimiento del director</span></div>
      <div class="vt" style="transition-delay:.5s"><b data-count="1">1</b><span>plan de gobernanza por capas</span></div>
      <div class="vt hot" style="transition-delay:.6s"><b><span data-count="6240">6.240</span> h</b><span>al año de capacidad liberada</span></div>
    </div>
  </div>
  <div class="ichips"><span>≈ $307.000 + IVA por sesión</span><span>Todo queda en EESE</span><span>Diciembre y estabilización sin costo</span><span>50% en diciembre · 50% el 16 de febrero</span></div>
  <p class="src" style="padding:10px 28px 20px"><b style="color:#fff">Vigencia de la propuesta: hasta el 31 de diciembre de 2026.</b></p>'''))

# 15 De dónde sale
S.append(section('reveal anim', '  ' + bar('De dónde sale el valor: del total a la sesión') + '''
  <div class="body">
    <div class="stack" role="img" aria-label="Componente fijo 16,9 millones, 50%; componente variable 16,9 millones, 50%">
      <div class="sfix" style="--w:50%"><span>Fijo IAM™ · $16.900.000 + IVA</span></div>
      <div class="svar" style="--w:50%"><span>11 personas · $16.900.000 + IVA</span></div>
    </div>
    <div class="casc">
      <div class="row2 top" style="transition-delay:.05s"><b>Inversión total<small>Programa completo</small></b><span class="v">$33.800.000 <small class="iva2">+ IVA</small></span></div>
      <div class="row2" style="transition-delay:.15s"><b>Fijo IAM™<small>Dirección, método, gobernanza y medición</small></b><span class="v">$16.900.000 <small class="iva2">+ IVA</small></span></div>
      <div class="row2" style="transition-delay:.25s"><b>Variable<small>Sesiones ilimitadas por persona</small></b><span class="v">$16.900.000 <small class="iva2">+ IVA</small></span></div>
      <div class="row2 red" style="transition-delay:.35s"><b>Por persona</b><span class="v">$1.536.364 <small class="iva2">+ IVA</small></span></div>
      <div class="row2 red" style="transition-delay:.45s"><b>Por sesión<small>÷ 110 sesiones estimadas</small></b><span class="v">≈ $307.273 <small class="iva2">+ IVA</small></span></div>
    </div>
    <p class="alert">⭕ Entre más use el equipo el calendario abierto, menor el valor por sesión.</p>
  </div>''', ' id="valor"'))

# 15b Simulador 3D
S.append(section('dark reveal', '  ' + bar('Simulador de inversión', '<span class="tag"><img src="{{GLOBITO}}" alt="">Valores + IVA</span>', True) + """
  <div class="body">
    <div class="s3">
      <div class="s3ctl">
        <span class="lab">PARTICIPANTES</span>
        <div class="s3pm"><button type="button" id="s_min" aria-label="Una persona menos">−</button><span class="s3n" id="s_n">11</span><button type="button" id="s_plus" aria-label="Una persona más">+</button></div>
        <div class="s3dots" id="s_dots" aria-hidden="true"></div>
        <span class="lab">ANTICIPO</span>
        <div class="s3pm"><button type="button" id="a_min" aria-label="Menos anticipo">−</button><span class="s3n" id="a_n">50%</span><button type="button" id="a_plus" aria-label="Más anticipo">+</button></div>
        <button type="button" class="s3reset" id="s_reset">Volver a la propuesta</button>
        <p class="s3note" id="s_note" aria-live="polite"></p>
      </div>
      <div class="s3main">
        <div class="s3tot"><span class="lab">VALOR DEL PROGRAMA</span><div><b id="s_tot">$33.800.000</b><span class="iv"> + IVA</span></div><span class="ps">≈ <span id="s_ps">$307.273</span> + IVA por sesión · <span id="s_sesc">110 sesiones</span></span></div>
        <div class="s3bars">
          <div class="s3col"><span class="v" id="s_fixv">$16,9 M + IVA</span><div class="sb3 fix" id="sb_fix"></div><small>Fijo IAM™<br>no cambia</small></div>
          <div class="s3col"><span class="v" id="s_varv">$16,9 M + IVA</span><div class="sb3 var" id="sb_var"></div><small>Variable<br><span id="s_varc">11 personas</span></small></div>
          <div class="s3col"><span class="v" id="s_sesv">$33,8 M + IVA</span><div class="sb3 ses" id="sb_ses"></div><small>Total<br>del programa</small></div>
        </div>
      </div>
      <div class="s3pay">
        <span class="lab">FLUJO DE PAGO</span>
        <div class="s3ring" id="s_ring"><div><b id="s_ringp">50%</b><span>anticipo</span></div></div>
        <div class="s3row"><i style="background:#FF3B3B"></i><span>Anticipo · diciembre</span><b id="s_ant">$16.900.000</b></div>
        <div class="s3row"><i style="background:#5A6B85"></i><span>Saldo · 16 de febrero</span><b id="s_sal">$16.900.000</b></div>
      </div>
    </div>
  </div>""", ' id="negociacion"'))

# 16 Forma de pago
S.append(section('reveal', '  ' + bar('Forma de pago') + '''
  <div class="body" style="background:#F4F4F5;justify-content:center">
    <div class="pago">
      <h3>Forma de Pago</h3>
      <p>El valor total del contrato se pagará en <b>dos desembolsos</b>: <b>el 50%</b> como anticipo, a la firma del contrato y del acta de inicio del proyecto, y <b>el 50% restante a los treinta (30) días</b> del inicio oficial del proyecto, el 16 de enero de 2027, es decir, el 16 de febrero de 2027, previa suscripción de un Acta de Avance firmada a satisfacción por la líder del proyecto designada por EESE Ingeniería, Karen.</p>
      <p><b>Por qué esta forma de pago.</b> IAM™ Intelligence es un programa de mentoría con alcances cuantitativos y cualitativos, no un proyecto de entregable único al cierre. El mayor esfuerzo se concentra en las primeras semanas: diagnóstico individual, línea base, gobernanza de la semana 1 y configuración de cada área. Por eso el avance se valida con la firma de la líder del proyecto sobre lo que se va logrando.</p>
      <p class="src">El Acta de Avance se suscribe dentro de los cinco (5) días hábiles anteriores al vencimiento; sin observaciones escritas, el pago se entiende exigible.</p>
    </div>
    <div class="paygrid">
      <div class="card k"><span class="big" style="font-size:44px">50%</span><p>Anticipo, firma del contrato y acta de inicio (diciembre de 2026): <b>$16.900.000 + IVA</b></p></div>
      <div class="card k"><span class="big" style="font-size:44px">50%</span><p>A los 30 días del inicio (16 de febrero de 2027), con Acta de Avance firmada por Karen, líder del proyecto: <b>$16.900.000 + IVA</b></p></div>
    </div>
    <p class="alert" style="margin-top:12px">⭕ Si EESE lo requiere, IAM™ está abierta a constituir pólizas de buen manejo del anticipo y de cumplimiento.</p>
  </div>'''))


# 16b Qué se decide
S.append(section('dark reveal', '  ' + bar('Qué se decide ahora: tres cosas, en este orden', '<span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™ · EESE 2027</span>', True) + """
  <div class="body" style="justify-content:center;min-height:440px;gap:22px">
    <p style="color:#E6E6E6;font-size:22px">Con estas tres decisiones, el programa arranca en diciembre con la dirección y el 16 de enero con todo el equipo.</p>
    <div class="cards c3">
      <div class="card k"><span class="big">01</span><p><b>Los participantes</b></p><p>Nombres y cargos de las 11 personas en las 3 áreas, con Karen como sponsor.</p></div>
      <div class="card k"><span class="big">02</span><p><b>La firma y el anticipo en diciembre</b></p><p>50% a la firma del contrato para reservar las fechas y arrancar con la dirección.</p></div>
      <div class="card k"><span class="big">03</span><p><b>La fecha del kickoff</b></p><p>Presencial o virtual, antes de las vacaciones del equipo, para sensibilizar a todos.</p></div>
    </div>
    <p class="roi" style="margin:0"><b>Inversión:</b> $33.800.000 + IVA · 50% a la firma en diciembre y 50% el 16 de febrero de 2027 con el Acta de Avance firmada por Karen · Vigencia hasta el 31 de diciembre de 2026.</p>
  </div>"""))

# 17 Cierre
S.append(section('dark reveal', '''  <div class="close">
    <div>
      <div class="logo-row"><img class="glob" src="{{GLOBITO}}" alt="Globito IAM™"><span class="wm" style="font-size:clamp(56px,7vw,88px)">IAM<sup>™</sup></span></div>
      <p style="color:#CFCFCF;margin-top:6px">Influence, AI &amp; Monetization</p>
      <div class="me"><img src="{{FOTO}}" alt="Sandra Curvelo"><div><b>Sandra Curvelo</b><span>Founder &amp; CSO, IAM™</span><span>Más de 10 años en procesos empresariales · consultora SAP</span></div></div>
      <div class="auth">
        <div><b>1.500+</b><span>profesionales mentoreados</span></div>
        <div><b>40+</b><span>empresas</span></div>
        <div><b>8</b><span>países LATAM</span></div>
      </div>
      <div class="progs">
        <span class="lab">ALGUNOS CLIENTES IAM™</span>
        <span>→ Comfacesar · IAM™ Intelligence e IAM™ Ambassadors, 2026</span>
        <span>→ Drummond · Grupo Bimbo · Bavaria · Grupo Abstract</span>
      </div>
    </div>
    <div class="closer">
      <p class="cq">"La inteligencia artificial no se hizo para pensar menos, <span>sino para pensar más."</span></p>
      <p class="cs">Gracias, Jaime Arturo y equipo de EESE.</p>
      <div class="cc"><span>WhatsApp <b>+57 316 532 7227</b></span><span><b>sandracurvelo@iamlatam.co</b></span><span><b>iamlatam.co</b></span></div>
    </div>
  </div>
  <div class="foot"><img src="{{GLOBITO}}" alt="">Propuesta vigente hasta el 31 de diciembre de 2026 · Sandra Curvelo · Founder &amp; CSO, IAM™ · linkedin.com/in/sandra-curvelo-iam · iamlatam.co</div>'''))
S[-1] = S[-1].replace('<span class="pageno"></span>', '<span class="pageno" style="color:#fff"></span>')


ORDER = ['aria-label="Portada"', 'id="proceso"', 'id="criterio"', '4 pruebas de concepto en vivo',
         'qué es y qué instala', 'id="participantes"', 'Plan de gobernanza', 'id="agentes"', 'Cronograma 2 meses', 'id="proyeccion"',
         'La Inversión', 'id="valor"', 'Forma de pago', 'Qué se decide ahora', 'class="close"', 'ANEXO',
         'id="negociacion"', 'Método DIAL-3R', 'id="bolsa"', 'Semaforización', 'Fase 2 · Hiperconectividad', 'Por qué ahora para EESE']
S.append(section('dark', """  <div class="anx"><span class="lab">ANEXO</span><h2>Material de apoyo</h2><p>Simulador de inversión · Método DIAL-3R™ · Tablero IAE™ · Macroprocesos · Fase 2 · Por qué ahora</p></div>""", ' id="anexo" aria-label="ANEXO"'))
_new = []
for key in ORDER:
    hits = [x for x in S if key in x]
    assert len(hits) >= 1, key
    _new.append(hits[0])
assert len(set(map(id, _new))) == len(_new) == len(S), (len(_new), len(S))
S = _new
body = '<main class="deck">\n\n' + '\n'.join(S) + '\n</main>\n'

# Extra JS: cronograma + simulador
extra_js = r"""
  /* Cronograma */
  (function(){
    var W=[['14 dic','Kickoff'],['21 dic a 15 ene','Vacaciones equipo'],['18 ene','Sem 1'],['25 ene','Sem 2'],['1 feb','Sem 3'],['8 feb','Sem 4'],['15 feb','Sem 5'],['22 feb','Sem 6'],['1 mar','Sem 7'],['8 mar','Sem 8'],['15 mar','Sem 9 · cierre'],['17 a 31 mar','Estabilización']];
    var A=[
      ['Kickoff de sensibilización','Presencial o virtual · todo el equipo',[[4,'Kickoff'],0,0,0,0,0,0,0,0,0,0,0]],
      ['Configuración y mapeo de procesos','Dashboard de procesos',[[2,'Configuración'],[1,'Director'],[4,'Dashboard'],[3,'Mapeo'],[2,'Mapeo'],0,0,0,0,0,0,0]],
      ['Sesiones con la dirección','Jaime Arturo · base de conocimiento',[[3,'Director'],[3,'Director'],[2,'Base'],[1,'Base'],0,[1,'Base'],0,0,[1,'Base'],0,0,0]],
      ['Sesiones abiertas en diciembre','Para quien quiera adelantar',['g','g',0,0,0,0,0,0,0,0,0,0]],
      ['Diagnóstico individual','1 por persona · 11',[0,0,[3,'6 ses.'],[3,'5 ses.'],0,0,0,0,0,0,0,0]],
      ['Sesión por área','3 sesiones',[0,0,0,[3,'3 ses.'],0,0,0,0,0,0,0,0]],
      ['Mentoría individual','Ilimitada · ≈96 estimadas',[0,0,0,[2,'8 ses.'],[4,'14 ses.'],[4,'14 ses.'],[4,'14 ses.'],[4,'14 ses.'],[3,'12 ses.'],[3,'12 ses.'],[2,'8 ses.'],'g']],
      ['Dirección y comité','Hitos del programa',[0,0,[3,'Acta de inicio'],0,0,[2,'Comité 1'],[3,'Acta de avance 16 feb'],0,0,0,[4,'Cierre 16 mar'],[3,'Cierre fase 1']]],
      ['Gobernanza','Por capas',[0,0,[3,'Semáforo'],[2,'Acceso'],[2,'Registro'],0,0,[2,'Comité'],0,0,[3,'Plan'],0]],
      ['Medición IAE™','Semanal',[0,0,[1,'Línea base'],[1,'IAE'],[1,'IAE'],[2,'IAE'],[2,'IAE'],[2,'IAE'],[2,'IAE'],[2,'IAE'],[4,'IAE final'],'g']]
    ];
    var th=document.querySelector('#crono thead tr'); if(!th) return;
    W.forEach(function(w,i){ var c=document.createElement('th'); if(i<2||i===11) c.className='c'; c.innerHTML=w[0]+'<small>'+w[1]+'</small>'; th.appendChild(c); });
    var cb=document.querySelector('#crono tbody'), k=0;
    A.forEach(function(r){
      var tr=document.createElement('tr'), h='<td class="rl">'+r[0]+'<small>'+r[1]+'</small></td>';
      r[2].forEach(function(c){ var d='transition-delay:'+(reduce?0:(k++*18))+'ms';
        if(c==='g') h+='<td class="cl vg" style="'+d+'">Si se requiere</td>';
        else if(!c) h+='<td class="cl v0" style="'+d+'"></td>';
        else h+='<td class="cl v'+c[0]+'" style="'+d+'">'+c[1]+'</td>'; });
      tr.innerHTML=h; cb.appendChild(tr);
    });
  })();


  /* Curva de valor acumulado */
  (function(){
    var g=document.getElementById('vgrid'); if(!g) return;
    var x0=56,x1=560,y0=20,y1=290,MAX=500;
    function X(m){return x0+(x1-x0)*m/12;} function Y(v){return y1-(y1-y0)*v/MAX;}
    var h='';[0,100,200,300,400,500].forEach(function(v){h+='<line x1="'+x0+'" x2="'+x1+'" y1="'+Y(v)+'" y2="'+Y(v)+'" stroke="#E4E4E7"/><text x="'+(x0-8)+'" y="'+(Y(v)+4)+'" text-anchor="end">'+v+'</text>';});
    [0,3,6,9,12].forEach(function(m){h+='<text x="'+X(m)+'" y="'+(y1+20)+'" text-anchor="middle">Mes '+m+'</text>';});
    h+='<line x1="'+x0+'" x2="'+x1+'" y1="'+Y(33.8)+'" y2="'+Y(33.8)+'" stroke="#0A0A0A" stroke-dasharray="5 5"/><text x="'+(x0+6)+'" y="'+(Y(33.8)-6)+'">Inversión $33,8 M</text>';
    g.innerHTML=h;
    [[1,156.3],[2,260.6],[3,469.0]].forEach(function(r){var d='M'+X(0)+' '+Y(0);for(var m=1;m<=12;m++){d+=' L'+X(m).toFixed(1)+' '+Y(r[1]*m/12).toFixed(1);}
      document.getElementById('vl'+r[0]).setAttribute('d',d); var t=document.getElementById('vt'+r[0]); t.setAttribute('x',X(12)+8); t.setAttribute('y',Y(r[1])+5); });
  })();


  /* Circuito administrativo en vivo */
  (function(){
    var box=document.getElementById('circ'); if(!box) return;
    var N=[['<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6h18v12H3z"/><path d="M3 7l9 6 9-6"/></svg>','Correo','Aceptación recibida','7:02 a. m.','Correo de aceptación de la Constructora E radicado en el proyecto P-2027-014 y asignado al ingeniero responsable',0],
           ['<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/></svg>','Contrato','Borrador y pólizas','7:04 a. m.','Contrato en borrador con el alcance de la oferta y solicitud de pólizas a la aseguradora',1],
           ['<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M14.5 9.5c-.6-.9-1.5-1.2-2.5-1.2-1.4 0-2.5.7-2.5 1.8 0 2.6 5.2 1.3 5.2 4 0 1.1-1.1 1.9-2.7 1.9-1.1 0-2.1-.4-2.7-1.3M12 6.8v1.5M12 15.9v1.4"/></svg>','Cobro','Anticipo 50%','7:06 a. m.','Cuenta de cobro del anticipo generada con los datos del contrato',1],
           ['<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="8.5" cy="8" r="3"/><circle cx="16" cy="9" r="2.5"/><path d="M3 19c0-3 2.5-5 5.5-5s5.5 2 5.5 5M14 19c.2-2.4 1.6-4 3.8-4 2 0 3.2 1.5 3.2 4"/></svg>','Bienvenida','Contactos enviados','8:15 a. m.','Carta de bienvenida enviada en el idioma del cliente, con ingeniero, digitación y administración',0],
           ['<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 16a8 8 0 0 1 16 0"/><path d="M2 16h20v3H2zM12 8V5M9 9l-1-3M15 9l1-3"/></svg>','Arranque','Jueves 10:00 a. m.','8:16 a. m.','Reunión de arranque agendada; se graba con aviso a los asistentes',0],
           ['<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 4h8v3H8z"/><path d="M6 5H4v16h16V5h-2"/><path d="M8 12l2 2 5-5M8 17h8"/></svg>','Acta','6 compromisos','Jueves','Acta de arranque con 6 compromisos y responsables enviada a los asistentes',0]];
    var W=['Asistente','Dirección administrativa','Auxiliar contable','Asistente','Ingeniero y dirección','Dirección']; var nodes=document.getElementById('cc_nodes'), feed=document.getElementById('cc_feed'), tok=document.getElementById('cc_tok'), fill=document.getElementById('cc_fill'), cnt=document.getElementById('cc_t');
    N.forEach(function(n,i){ var d=document.createElement('div'); d.className='cnode'; d.id='cn'+i; d.innerHTML='<div class="ic">'+n[0]+'</div><span class="nm">'+n[1]+'</span><span class="who">'+W[i]+'</span><span class="st">En espera</span>'; nodes.appendChild(d); });
    function pos(i){ return (8.33+i*16.67)+'%'; }
    function ev(n,wait){ var e=document.createElement('div'); e.className='ev'+(wait?' w':''); e.innerHTML='<time>'+n[3]+'</time><span>'+n[4]+'</span>'+(wait?'<span class="pend">Esperando a Karen</span>':'<span class="ok">Hecho</span>'); feed.insertBefore(e,feed.firstChild); while(feed.children.length>4) feed.removeChild(feed.lastChild); return e; }
    function reset(){ for(var i=0;i<N.length;i++){ var c=document.getElementById('cn'+i); c.className='cnode'; c.querySelector('.st').textContent='En espera'; } feed.innerHTML=''; tok.style.left=pos(0); fill.style.width='0'; cnt.textContent='0 pasos'; }
    var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(reduce){ N.forEach(function(n,i){ var c=document.getElementById('cn'+i); c.className='cnode done'; c.querySelector('.st').textContent=n[2]; }); ev(N[5],0); ev(N[4],0); fill.style.width='100%'; tok.style.left=pos(5); cnt.textContent='6 de 6 pasos'; return; }
    var i=0, timer=null;
    function step(){
      if(i>=N.length){ cnt.textContent='6 de 6 pasos · completo'; timer=later(function(){ reset(); i=0; timer=later(step,1500); },9000); return; }
      var n=N[i], c=document.getElementById('cn'+i);
      tok.style.left=pos(i); fill.style.width=(i/(N.length-1)*100)+'%';
      c.className='cnode on'; c.querySelector('.st').textContent='Procesando…';
      var k=i; i++;
      setTimeout(function(){
        if(n[5]){ c.className='cnode wait'; c.querySelector('.st').textContent='Esperando a Karen'; var e=ev(n,1);
          setTimeout(function(){ c.className='cnode done'; c.querySelector('.st').textContent=n[2]; e.className='ev'; var b=e.querySelector('.pend'); b.className='ok'; b.textContent='Aprobado por Karen ✓'; cnt.textContent=(k+1)+' de 6 pasos'; timer=later(step,3800); },4800);
        } else { c.className='cnode done'; c.querySelector('.st').textContent=n[2]; ev(n,0); cnt.textContent=(k+1)+' de 6 pasos'; timer=later(step,4200); }
      },2600);
    }
    reset();
    var started=false, cpaused=false;
    function later(fn,ms){ return setTimeout(function w(){ if(cpaused){ setTimeout(w,400); return; } fn(); },ms); }
    var pb=document.getElementById('cc_pause'); if(pb) pb.onclick=function(){ cpaused=!cpaused; pb.textContent=cpaused?'▶ Reanudar':'⏸ Pausar'; pb.setAttribute('aria-pressed',cpaused); };
    function go(){ if(started) return; started=true; timer=setTimeout(step,600); }
    if('IntersectionObserver' in window){ new IntersectionObserver(function(es){ es.forEach(function(x){ if(x.isIntersecting) go(); }); },{threshold:.3}).observe(box); } else go();
  })();

  /* Simulador 3D */
  (function(){
    if(!document.getElementById('s_n')) return;
    var FIX=16900000, PP=16900000/11, SES=10, MIN=8, MAX=15, n=11, ant=50, MAXV=40000000, H=230;
    var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function cop(x){ return '$'+Math.round(x).toLocaleString('es-CO'); }
    function mill(x){ return '$'+(x/1e6).toFixed(1).replace('.',',')+' M + IVA'; }
    var el=function(id){ return document.getElementById(id); };
    var cur={t:FIX+PP*11,a:(FIX+PP*11)/2};
    function tween(key,to,fn){ if(reduce){cur[key]=to;fn(to);return;} var from=cur[key],t0=null; function st(t){ if(!t0)t0=t; var p=Math.min(1,(t-t0)/600), v=from+(to-from)*(1-Math.pow(1-p,3)); fn(v); if(p<1) requestAnimationFrame(st); else cur[key]=to; } requestAnimationFrame(st); }
    function dots(){ var h=''; for(var i=1;i<=MAX;i++){ h+='<i class="'+(i<=n?'on':'')+(i<=MIN?' min':'')+'"></i>'; } el('s_dots').innerHTML=h; }
    function upd(){
      var v=PP*n, t=FIX+v, s=n*SES, a=t*ant/100, ps=t/s;
      el('s_n').textContent=n; el('a_n').textContent=ant+'%'; el('s_ringp').textContent=ant+'%';
      tween('t',t,function(x){ el('s_tot').textContent=cop(x); });
      tween('a',a,function(x){ el('s_ant').textContent=cop(x)+' + IVA'; el('s_sal').textContent=cop(cur.t&&t?t-x:0)+' + IVA'; });
      el('s_fixv').textContent=mill(FIX); el('s_varv').textContent=mill(v); el('s_sesv').textContent=mill(t); el('s_ps').textContent=cop(ps);
      el('s_varc').textContent=n+' personas'; el('s_sesc').textContent=s+' sesiones';
      el('sb_fix').style.height=(FIX/MAXV*H)+'px'; el('sb_var').style.height=(v/MAXV*H)+'px'; el('sb_ses').style.height=(t/MAXV*H)+'px';
      el('s_ring').style.setProperty('--p',ant);
      el('s_min').disabled=(n<=MIN); el('s_plus').disabled=(n>=MAX); el('a_min').disabled=(ant<=30); el('a_plus').disabled=(ant>=70);
      var msg=[]; if(n===MIN) msg.push('Mínimo del programa: 8 participantes.'); else if(n<11) msg.push('El componente fijo se mantiene.'); else if(n>11) msg.push('Por encima del alcance propuesto.');
      el('s_note').textContent=msg.join(' ');
      dots();
    }
    el('s_min').onclick=function(){ if(n>MIN){n--;upd();} };
    el('s_plus').onclick=function(){ if(n<MAX){n++;upd();} };
    el('a_min').onclick=function(){ if(ant>30){ant-=10;upd();} };
    el('a_plus').onclick=function(){ if(ant<70){ant+=10;upd();} };
    el('s_reset').onclick=function(){ n=11; ant=50; upd(); };
    var box=el('negociacion'), done=false;
    function go(){ if(done) return; done=true; upd(); }
    dots();
    if('IntersectionObserver' in window){ new IntersectionObserver(function(es){ es.forEach(function(x){ if(x.isIntersecting) go(); }); },{threshold:.3}).observe(box); } else go();
  })();
"""
script2 = script.replace("  var FR=[", extra_js + "\n  var FR=[", 1)
assert script2 != script

# PoC 4: rutina administrativa (de la aceptación al arranque)
POC4 = """,
   {t:'Rutina administrativa', ag:'Agente administrativo', ba:'Antes: 1 a 2 días entre la aceptación y la reunión de arranque · Con el agente: el mismo día, con la firma de la sponsor',
    k:[['Proyectos en arranque',3,0,''],['Pasos ejecutados hoy',18,3,''],['Pendientes de firma de Karen',2,0,'']],
    th:['Paso','Proyecto','Disparador','Dato clave','Responsable','Resultado del agente'],
    rows:[['1 · Aceptación','Conjunto de 6 torres','Correo del cliente, 7:02 a. m.','Oferta OF-118 aceptada','Asistente',G+'Radicado'+E,'Correo de aceptación de la Constructora E radicado en el proyecto P-2027-014 y asignado al ingeniero responsable',0],
          ['2 · Contrato y pólizas','Conjunto de 6 torres','Valor supera el umbral de pólizas','Póliza de cumplimiento','Dirección administrativa',Y+'Pólizas solicitadas'+E,'Contrato en borrador con el alcance de la oferta y solicitud de pólizas de cumplimiento a la aseguradora',1],
          ['3 · Cuenta de cobro','Conjunto de 6 torres','Contrato firmado','Anticipo del 50%','Auxiliar contable',G+'Lista para firma'+E,'Cuenta de cobro del anticipo generada con los datos del contrato; lista para la firma de Karen',1],
          ['4 · Bienvenida','Conjunto de 6 torres','Anticipo facturado','Contactos del proyecto','Asistente',G+'Carta enviada'+E,'Carta de bienvenida enviada con los contactos del proyecto: ingeniero responsable, digitación y administración',0],
          ['5 · Arranque','Conjunto de 6 torres','Carta enviada','Jueves, 10:00 a. m.','Dirección',G+'Reunión agendada'+E,'Reunión de arranque agendada con agenda de alcance, expectativas y sistema estructural; se graba con aviso a los asistentes',0],
          ['6 · Acta','Conjunto de 6 torres','Fin de la reunión','6 compromisos con fecha','Dirección',Y+'Acta para revisión'+E,'Acta de arranque con 6 compromisos y responsables enviada a los asistentes para revisión',0]],
    viz:'none'}"""
script2 = script2.replace("viz:'gauges'}\n  ];", "viz:'gauges'}" + POC4 + "\n  ];", 1)
assert POC4 in script2

POC1 = """{t:'Ofertas con el criterio del director', ag:'Agente de ofertas', ba:'Antes: 1 a 2 días armando cada oferta · Con el agente: borrador en 1 hora, el director ajusta el valor y firma',
    k:[['Solicitudes de oferta del mes',9,0,''],['Ofertas listas para el director',4,1,''],['Cartas de aceptación enviadas',2,0,'']],
    th:['Cliente','Proyecto','Área','Servicio','Base usada','Resultado del agente'],
    rows:[['Constructora A · cliente histórico','Torre residencial de 18 pisos','24.000 m²','Diseño estructural','Oferta modelo de torres',G+'Lista para el director'+E,'Constructora A: oferta armada con la oferta modelo de torres y el alcance del correo; el director ajusta el valor y firma',1],
          ['Industrial C','Nave con luces de 30 m','8.000 m²','Diseño y fundaciones','Oferta modelo de naves',Y+'Alcance ajustado'+E,'Industrial C pidió incluir fundaciones: alcance recalculado con el criterio de la oferta modelo, espera al director',1],
          ['Conjunto D','Edificio de 1985','6.200 m²','Estudio de vulnerabilidad','Oferta especial',Y+'Insumos listos'+E,'Conjunto D es un estudio especial: el agente reunió planos, año de construcción y norma aplicable para que el director prepare la oferta',0],
          ['Constructora E','Conjunto de 6 torres','40.000 m²','Diseño estructural','Oferta aceptada',G+'Carta de aceptación'+E,'Constructora E aceptó: carta de agradecimiento con los contactos del proyecto lista y rutina administrativa activada',0]],
    viz:'none'},
   """
i1 = script2.index("{t:'Propuestas a constructoras'"); i2 = script2.index("{t:'Proyectos y revisión NSR-10'")
script2 = script2[:i1] + POC1 + script2[i2:]
script2 = script2.replace("'\">📐 '+l[2]", "'\">'+l[2]")

# Count fix: pager "x / 10" will be updated by JS upd()
out = head + body + script2
open(root + 'eese/src-propuesta-eese.html', 'w').write(out)
g = 'data:image/png;base64,' + base64.b64encode(open('/home/user/Play-Sales-Revolution-AI/marca/iam-globito.png', 'rb').read()).decode()
e = 'data:image/png;base64,' + base64.b64encode(open(root + 'eese/logo-eese-oscuro.png', 'rb').read()).decode()
f = 'data:image/jpeg;base64,' + base64.b64encode(open('/home/user/Play-Sales-Revolution-AI/marca/sandra-curvelo-social-selling.jpg', 'rb').read()).decode()
open(root + 'eese/propuesta-iam-intelligence-eese.html', 'w').write(out.replace('{{GLOBITO}}', g).replace('{{EESE}}', e).replace('{{FOTO}}', f))
print('ok', out.count('<section'), 'Ultracem' in out)
