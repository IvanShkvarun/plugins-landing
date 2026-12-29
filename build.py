import os, html
OUT = "site"
FIN = "https://claude.ai/customize/plugins/id/f40c6be5-c117-43d6-a262-78391516f09a%40anthropic-plugin-directory?via=directory"
FAM = "https://claude.ai/customize/plugins/id/e8d68199-0ab8-4fcb-9c54-6cd93660db06%40anthropic-plugin-directory?via=directory"
U = "utm_source=plugins-trusterity-app&utm_medium=landing"

CSS = """
@font-face{font-family:Gramercy;src:url(/assets/gramercy.woff) format('woff');font-weight:500;font-display:swap}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:#FAFAFA;color:#000;font:500 17px/1.55 Inter,-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif}
a{color:inherit}
.w{max-width:1040px;margin:0 auto;padding:0 24px}
header{padding:22px 0}header .w{display:flex;align-items:center;justify-content:space-between;gap:16px}
header img{height:26px;display:block}
header nav a{margin-left:18px;font-size:15px;text-decoration:none;opacity:.7}header nav a:hover{opacity:1}
.hero{padding:56px 0 40px}
.kick{display:inline-block;font-size:13px;letter-spacing:.06em;text-transform:uppercase;padding:6px 12px;border-radius:999px;background:#fff;border:1px solid #e6e6e6}
h1{font-family:Gramercy,Georgia,serif;font-weight:500;font-size:clamp(38px,6vw,64px);line-height:1.04;margin:22px 0 18px;letter-spacing:-.01em}
h2{font-family:Gramercy,Georgia,serif;font-weight:500;font-size:clamp(28px,3.6vw,40px);line-height:1.1;margin:0 0 22px}
.lead{font-size:20px;max-width:640px;margin:0 0 30px;color:#333}
.btn{display:inline-flex;align-items:center;gap:10px;background:#000;color:#fff;text-decoration:none;padding:16px 26px;border-radius:999px;font-weight:600;font-size:17px}
.btn:hover{background:#222}.btn.alt{background:#fff;color:#000;border:1px solid #000}
.row{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.note{font-size:14px;color:#555;margin-top:14px}
.grad{height:6px;border-radius:6px;margin:8px 0 0;background:linear-gradient(90deg,#FFBC25,#FF773D,#3CBBCE,#405FF5)}
section{padding:44px 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}
.card{background:#fff;border:1px solid #e8e8e8;border-radius:22px;padding:26px;display:flex;flex-direction:column}
.card h3{margin:0 0 8px;font-size:21px}.card p{margin:0 0 16px;color:#333}
.tag{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:#666;margin-bottom:10px}
.prompt{margin-top:auto;background:#f4f4f4;border-radius:14px;padding:14px 14px 12px;font-size:15px;position:relative}
.prompt span{display:block;font-size:12px;color:#666;margin-bottom:4px}
.copy{margin-top:8px;font:600 13px Inter,sans-serif;border:0;background:#000;color:#fff;border-radius:999px;padding:7px 14px;cursor:pointer}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;counter-reset:s}
.steps div{background:#fff;border:1px solid #e8e8e8;border-radius:22px;padding:22px}
.steps div:before{counter-increment:s;content:counter(s);display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#000;color:#fff;font-weight:700;margin-bottom:12px}
.steps b{display:block;margin-bottom:4px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.facts div{padding:18px 20px;border-radius:18px;background:#fff;border:1px solid #e8e8e8;font-size:15px}
.facts b{display:block;font-size:17px;margin-bottom:2px}
.cta{background:#000;color:#fff;border-radius:28px;padding:44px 34px}
.cta h2{color:#fff}.cta p{color:#ccc;max-width:620px}
.cta .btn{background:#fff;color:#000}.cta .btn.alt{background:transparent;color:#fff;border-color:#fff}
.more{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.more a{display:block;text-decoration:none;background:#fff;border:1px solid #e8e8e8;border-radius:18px;padding:18px 20px}
.more a b{display:block}.more a span{font-size:14px;color:#555}
.tf{display:flex;gap:20px;align-items:center;flex-wrap:wrap;background:#fff;border:1px solid #e8e8e8;border-radius:22px;padding:24px 26px}
.tf img{height:30px}.tf p{margin:0;flex:1;min-width:240px}
footer{padding:40px 0 56px;font-size:14px;color:#555}footer .links a{margin-right:16px}
@media(max-width:620px){header nav{display:none}.hero{padding:30px 0 24px}}
.pick{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px}
.pick a{text-decoration:none;background:#fff;border:1px solid #e8e8e8;border-radius:26px;padding:30px;display:block}
.pick a:hover{border-color:#000}.pick h3{font-family:Gramercy,Georgia,serif;font-weight:500;font-size:32px;margin:6px 0 10px}
.pick p{color:#333;margin:0 0 16px}.pick .go{font-weight:600}
"""

JS = """<script>
document.querySelectorAll('.copy').forEach(function(b){b.addEventListener('click',function(){
var t=b.parentNode.querySelector('q').textContent;
function ok(){b.textContent='Copied';setTimeout(function(){b.textContent='Copy'},1500)}
if(navigator.clipboard){navigator.clipboard.writeText(t).then(ok,ok)}else{ok()}})});
(function(){var src='';try{var u=new URLSearchParams(location.search).get('utm_source')||'';
var r=document.referrer||'';
if(/^(meta|facebook|fb|instagram|ig)$/i.test(u)||/facebook[.]|instagram[.]/i.test(r))src='meta';
else if(/^google$/i.test(u)||/google[.]/i.test(r))src='google';
else if(u||r&&r.indexOf(location.host)<0)src='other';
if(src)sessionStorage.setItem('plgsrc',src);else src=sessionStorage.getItem('plgsrc')||'';}catch(e){}
if(!src)return;document.querySelectorAll('a[href="/go/finance/"],a[href="/go/family/"]').forEach(function(a){a.setAttribute('href',a.getAttribute('href')+src+'/')});})();
</script>"""

def head(title, desc, path, noindex=False):
    url = "https://plugins.trusterity.app" + path
    img = "og-finance.jpg" if "finance" in path else "og-family.jpg" if "family" in path else "og-home.jpg"
    rob = '<meta name="robots" content="noindex">' if noindex else ''
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">{rob}
<link rel="canonical" href="{url}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:image" content="https://plugins.trusterity.app/assets/{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:site_name" content="Trusterity"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://plugins.trusterity.app/assets/{img}">
<link rel="preload" href="/assets/gramercy.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="/assets/site.css"><script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "5cc403a9716e46b5a3f4fde3abe37200"}}'></script></head><body>"""

HEADER = """<header><div class="w"><a href="/"><img src="/assets/logo.svg" alt="Trusterity"></a>
<nav><a href="/finance/">For finance teams</a><a href="/family/">For families</a></nav></div></header>"""

def footer():
    return f"""<footer><div class="w"><p>Free and open source, made by <a href="https://trusterity.io/?{U}">Trusterity</a>. Claude is a product of Anthropic; these plugins are made by Trusterity.</p>
<p class="links"><a href="https://trusterity.io/privacy-policy?{U}">Privacy</a><a href="https://trusterity.io/terms-of-service?{U}">Terms</a><a href="https://github.com/IvanShkvarun">GitHub</a></p></div></footer>{JS}</body></html>"""

def card(tag, title, text, prompt):
    return f"""<div class="card"><div class="tag">{tag}</div><h3>{title}</h3><p>{text}</p>
<div class="prompt"><span>Try asking Claude</span><q>{html.escape(prompt)}</q><br><button class="copy" type="button">Copy</button></div></div>"""

def tframe(medium):
    return f"""<div class="tf"><img src="/assets/tframe.svg" alt="T-Frame"><p><b>Got a message you're not sure about?</b> T-Frame is our free Chrome extension: paste a suspicious message and see the warning signs before you reply.</p>
<a class="btn alt" href="https://trusterity.io/t-frame?utm_source=plugins-trusterity-app&utm_medium={medium}">Get T-Frame</a></div>"""

def steps(name):
    return f"""<section><div class="w"><h2>Set up in a minute</h2><div class="steps">
<div><b>Open it in Claude</b>Press "Get it in Claude". You need a Claude account.</div>
<div><b>Add {name}</b>Add it from the Claude directory. No sign-up with us.</div>
<div><b>Just ask</b>Start a new chat and ask in your own words, in your language. Claude picks the right guide.</div>
</div></div></section>"""

def page(slug, title, desc, kick, h1, lead, plugname, go, gh, cards, facts, extra, medium):
    s = head(title, desc, f"/{slug}/") + HEADER
    s += f"""<div class="hero"><div class="w"><span class="kick">{kick}</span><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="row"><a class="btn" href="/go/{slug}/">Get it in Claude &rarr;</a><a class="btn alt" href="{gh}">View on GitHub</a></div>
<p class="note">Free. No sign-up. Open source. Works in Claude on the web, desktop and phone.</p><div class="grad"></div></div></div>"""
    s += f"""<section><div class="w"><h2>Three guides inside {plugname}</h2><div class="cards">{''.join(cards)}</div></div></section>"""
    s += steps(plugname)
    s += f"""<section><div class="w"><div class="facts">{''.join(f'<div><b>{a}</b>{b}</div>' for a,b in facts)}</div></div></section>"""
    s += extra
    s += f"""<section><div class="w"><div class="cta"><h2>Make {plugname} part of your Claude</h2><p>One click to add it. Then ask Claude whenever something feels off.</p>
<div class="row"><a class="btn" href="/go/{slug}/">Get it in Claude &rarr;</a><a class="btn alt" href="{gh}">Read the code</a></div></div></div></section>"""
    s += f"""<section><div class="w">{tframe(medium)}</div></section>""" + footer()
    os.makedirs(f"{OUT}/{slug}", exist_ok=True)
    open(f"{OUT}/{slug}/index.html", "w").write(s)

fin_cards = [
 card("Invoice check", "Check before you pay", "Paste an invoice, a \"we changed our bank details\" email or an urgent payment request. Claude walks through the red flags and tells you exactly how to verify it.", "Our supplier says they changed banks and wants payment today. Is this OK?"),
 card("After a breach", "Breach: what next?", "A supplier, a hotel, a shop or your bank had a data breach. Learn what leaked, which scam messages usually follow, and what to do now, with sources.", "Our booking software supplier was breached. What should we tell our customers?"),
 card("Staff quiz", "Scam quiz for your team", "A short scam-awareness quiz tailored to the role: finance, HR, sales, support. Play it in the chat or get it written out to share with the team.", "Test my finance team with 5 questions on payment fraud."),
]
fin_facts = [("No sign-up","Nothing to register, no account with us."),("Open source","Every instruction is public on GitHub."),("Any language","Ask in English, Dutch, German or your own language."),("Clear next steps","Stop, check, call back: always on a number you already had.")]
fin_extra = f"""<section><div class="w"><div class="tf"><p><b>Worried about your company's brand being used in scams?</b> Get a free Fraud Exposure Snapshot: lookalike domains, fake pages and the scams aimed at your customers and staff.</p>
<a class="btn" href="https://trusterity.io/fraud-exposure-snapshot?utm_source=plugins-trusterity-app&utm_medium=finance">Get the free snapshot</a></div></div></section>"""
page("finance", "Scam-Free Finance for Claude: check invoices and payment requests before you pay",
 "Free Claude plugin by Trusterity: check invoices and bank-change emails, see what a data breach means for you, and quiz your team on scams.",
 "Free plugin for Claude", "Stop fake invoices before you pay them.",
 "Scam-Free Finance turns Claude into a fraud check for finance teams and small businesses: invoices, bank-change requests, CEO messages and data breaches.",
 "Scam-Free Finance", "/go/finance/", "https://github.com/IvanShkvarun/scam-free-finance", fin_cards, fin_facts, fin_extra, "finance")

fam_cards = [
 card("Family plan", "A family plan in 10 minutes", "Agree a call-back rule and a family safe phrase against \"Hi Mum, new number\" texts and voice-clone calls. Get a card to print and stick on the fridge.", "How do I protect my parents from phone and WhatsApp scams?"),
 card("After a scam", "What to do after a scam", "Paid a fake shop, shared a bank code, sent crypto? Get the steps in the right order for your country, and avoid the \"recovery\" scams that follow.", "I sent 400 euros to a fake online shop. What do I do now?"),
 card("Quiz", "Scam or legit? A quick game", "Realistic texts, emails and calls, one at a time. Play alone, with an older relative, or with your kids, and learn the signs together.", "Make a scam quiz for my mum, she's 72."),
]
fam_facts = [("No sign-up","Nothing to register, no account with us."),("Kind, not scary","Plain words, no blame. It's never your fault."),("Any language","Ask in English, Dutch, German or your own language."),("Real next steps","Who to call first, where to report, what to keep.")]
fam_extra = f"""<section><div class="w"><h2>Free tools that go with it</h2><div class="more">
<a href="https://familysafeword.org/?{U}"><b>Family Safe Word</b><span>Make a safe phrase for your family.</span></a>
<a href="https://callmefirst.org/?{U}"><b>Call Me First</b><span>The call-back rule, explained for parents.</span></a>
<a href="https://howtoreportascam.com/?{U}"><b>How to report a scam</b><span>Where to report, by country.</span></a>
<a href="https://scamsimulator.org/?{U}"><b>Scam Simulator</b><span>Play the scammer and learn the tricks.</span></a>
</div></div></section>"""
page("family", "Scam-Free Family for Claude: protect your parents and kids from scams",
 "Free Claude plugin by Trusterity: a family plan against phone and WhatsApp scams, what to do after a scam, and a scam-or-legit game.",
 "Free plugin for Claude", "Keep your family one step ahead of scammers.",
 "Scam-Free Family helps you set up a family safe phrase, know what to do after a scam, and practise spotting fakes together, right in Claude.",
 "Scam-Free Family", "/go/family/", "https://github.com/IvanShkvarun/scam-free-family", fam_cards, fam_facts, fam_extra, "family")

# home
s = head("Free Claude plugins against scams | Trusterity", "Two free Claude plugins by Trusterity: Scam-Free Finance for businesses and Scam-Free Family for families.", "/") + HEADER
s += f"""<div class="hero"><div class="w"><span class="kick">Free plugins for Claude</span><h1>Ask Claude before you pay, reply or panic.</h1>
<p class="lead">Two free, open-source plugins that teach Claude how to spot scams and what to do next. Pick the one for you.</p><div class="grad"></div></div></div>
<section><div class="w"><div class="pick">
<a href="/finance/"><div class="tag">For finance teams and small businesses</div><h3>Scam-Free Finance</h3><p>Invoice and bank-change checks, data breaches, a scam quiz for staff.</p><span class="go">See Scam-Free Finance &rarr;</span></a>
<a href="/family/"><div class="tag">For you and your family</div><h3>Scam-Free Family</h3><p>A family safe phrase, what to do after a scam, a scam-or-legit game.</p><span class="go">See Scam-Free Family &rarr;</span></a>
</div></div></section><section><div class="w">{tframe('home')}</div></section>""" + footer()
open(f"{OUT}/index.html", "w").write(s)

# go redirect pages: counted as a page view, then sent on to the directory
def go(slug, dest, name):
    d = html.escape(dest)
    s = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Opening {name} in Claude…</title><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css"><noscript><meta http-equiv="refresh" content="0;url={d}"></noscript><script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "5cc403a9716e46b5a3f4fde3abe37200"}}'></script></head>
<body><div class="w" style="padding-top:18vh;text-align:center"><img src="/assets/favicon.svg" alt="" style="height:48px">
<h2 style="margin-top:22px">Opening {name} in Claude…</h2><p>If nothing happens, <a href="{d}">click here</a>.</p></div>
<script>setTimeout(function(){{location.replace({dest!r})}},900);</script></body></html>"""
    os.makedirs(f"{OUT}/go/{slug}", exist_ok=True)
    open(f"{OUT}/go/{slug}/index.html", "w").write(s)
    # per-source copies (/go/<slug>/<src>/) so Cloudflare shows install clicks by ad channel
    for src in ("google", "meta", "other"):
        os.makedirs(f"{OUT}/go/{slug}/{src}", exist_ok=True)
        open(f"{OUT}/go/{slug}/{src}/index.html", "w").write(s)
go("finance", FIN, "Scam-Free Finance")
go("family", FAM, "Scam-Free Family")

open(f"{OUT}/assets/site.css", "w").write(CSS)
open(f"{OUT}/404.html", "w").write(head("Not found", "Page not found", "/404", True) + HEADER + '<div class="hero"><div class="w"><h1>Page not found</h1><p class="lead"><a href="/">Back to the plugins</a></p></div></div>' + footer())
open(f"{OUT}/robots.txt", "w").write("User-agent: *\nDisallow: /go/\nSitemap: https://plugins.trusterity.app/sitemap.xml\n")
open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>https://plugins.trusterity.app{p}</loc></url>' for p in ["/","/finance/","/family/"]) + '</urlset>')
print("ok")
