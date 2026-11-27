import html
def dots(n, filled):
    return '<div class="dots">' + ''.join('<i class="y"></i>' if k < filled else '<i></i>' for k in range(n)) + '</div>'
def ico(name, color="#DF825F"):
    s = {
     "idea": '<circle cx="32" cy="26" r="14"/><path d="M26 42h12M28 48h8M32 12V6M18 14l-4-4M46 14l4-4"/>',
     "people": '<circle cx="22" cy="22" r="7"/><circle cx="44" cy="24" r="6"/><path d="M8 50c0-9 6-15 14-15s14 6 14 15M36 50c0-7 4-12 10-12s10 5 10 12"/>',
     "chart": '<path d="M10 52V12M10 52h46"/><rect x="18" y="32" width="8" height="16"/><rect x="31" y="22" width="8" height="26"/><rect x="44" y="38" width="8" height="10"/>',
     "wrench": '<path d="M44 10a12 12 0 0 0-11 16L10 49l5 5 23-23a12 12 0 0 0 16-11l-8 8-6-2-2-6z"/>',
     "repeat": '<path d="M14 26a18 18 0 0 1 32-8l4 4M50 38a18 18 0 0 1-32 8l-4-4"/><path d="M50 12v10H40M14 52V42h10"/>',
     "laptop": '<rect x="12" y="14" width="40" height="28" rx="3"/><path d="M6 50h52"/>',
     "clock": '<circle cx="32" cy="32" r="20"/><path d="M32 18v14l9 6"/>',
     "gift": '<rect x="10" y="26" width="44" height="26"/><rect x="8" y="18" width="48" height="8"/><path d="M32 18v34M32 18c-4-10-14-10-14-4s10 4 14 4zM32 18c4-10 14-10 14-4s-10 4-14 4z"/>',
    }[name]
    return f'<svg class="big-icon" viewBox="0 0 64 64" fill="none" stroke="{color}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">{s}</svg>'
foot = lambda n: f'<div class="foot"><span>Henry Chua · Test your idea on 100 AI buyers</span><span>page {n}</span></div>'
H = f'''<!doctype html><html><head><meta charset="utf-8"><title>Test your idea on 100 AI buyers</title><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="extra.css"></head><body>

<section class="page cover">
  <span class="pill">Free · Beginner friendly</span>
  <div class="big">Test your idea<br>on <i>100 AI buyers</i>.</div>
  <p class="sub">Find out why people would say no, before you spend a cent.</p>
  <div style="max-width:88mm;margin:22px 0 0">{dots(100, 0).replace('background:#D9D6D1','')}</div>
  <div class="who">By Henry Chua. Free and open source. Nothing here is sponsored.<br><br>github.com/EasyAIHenry/buyer-test</div>
  <div class="receipt torn"><div class="hand mute">you will need</div><div class="n">5 min</div><div>Claude Code on your computer, and one idea you want to check.</div></div>
</section>

<section class="page">
  <span class="tag">the big picture</span>
  <h2 class="h1c" style="margin-top:12px">What you are about to do</h2>
  <p class="lead">You describe your idea. 100 pretend customers react to it. You fix what put them off.</p>
  <div class="bigflow">
    <div class="c"><span class="num">1</span>{ico("idea")}Your idea<small>5 quick questions</small></div>
    <div class="c"><span class="num">2</span>{ico("people")}100 AI buyers<small>each one different</small></div>
    <div class="c"><span class="num">3</span>{ico("chart")}Who says yes<small>and why not</small></div>
    <div class="c"><span class="num">4</span>{ico("wrench")}Fix the offer<small>answer the no's</small></div>
    <div class="c"><span class="num">5</span>{ico("repeat")}Test again<small>same buyers</small></div>
  </div>
  <div class="note ruled"><h3>Why bother?</h3><p style="margin:0">Most ideas fail for a reason a customer could have told you in one sentence. This gets you those sentences for free, in minutes, before you build anything.</p></div>
  <div class="callout"><b>Important.</b> The buyers are pretend. They show you what you missed. They do not predict your sales. Always ask 5 real people after.</div>
  <h3 style="margin-top:18px">You will end up with</h3>
  <div class="three">
    <div class="card" style="text-align:center">{ico("chart")}<b>A score</b><br><span class="small mute">how many of 100 would buy</span></div>
    <div class="card" style="text-align:center">{ico("people")}<b>The reasons</b><br><span class="small mute">why the others said no</span></div>
    <div class="card win" style="text-align:center">{ico("gift")}<b>A better offer</b><br><span class="small mute">tested on the same buyers</span></div>
  </div>
  {foot(2)}
</section>

<section class="page">
  <div class="step"><div class="badge">1</div><div><h3>Open Claude Code</h3><p class="mute" style="margin:0">This is where you will type the commands.</p></div></div>
  <div class="three" style="margin:14px 0">
    <div class="card" style="text-align:center">{ico("laptop")}<b>Open the Claude app</b></div>
    <div class="card" style="text-align:center"><div class="n" style="color:var(--coral)">Code</div><b>Click the Code tab</b></div>
    <div class="card" style="text-align:center"><div class="n" style="color:var(--coral)">📁</div><b>Pick any folder to work in</b></div>
  </div>
  <p class="caption">No Claude app yet? Get it free at claude.com. You need an account to use Claude Code.</p>

  <div class="step" style="margin-top:22px"><div class="badge">2</div><div><h3>Install the Buyer Test skills</h3><p class="mute" style="margin:0">Copy the two lines below into Terminal. Press Enter after each.</p></div></div>
  <div class="term"><div class="bar"><i></i><i></i><i></i></div><pre><b>git clone</b> https://github.com/EasyAIHenry/buyer-test.git
<b>mkdir -p</b> ~/.claude/skills &amp;&amp; <b>cp -r</b> buyer-test/skills/* ~/.claude/skills/</pre></div>
  <div class="three">
    <div class="card" style="text-align:center"><div class="n">1</div><b>Open Terminal</b><br><span class="small mute">press Cmd + Space, type Terminal</span></div>
    <div class="card" style="text-align:center"><div class="n">2</div><b>Paste, press Enter</b><br><span class="small mute">one line at a time</span></div>
    <div class="card win" style="text-align:center"><div class="n">3</div><b>Restart Claude Code</b><br><span class="small mute">now it knows 3 new commands</span></div>
  </div>
  <div class="note"><h3>Check it worked</h3><p style="margin:0">In Claude Code type <code>/buyer</code>. You should see <code>/buyer-idea</code>, <code>/buyer-panel</code> and <code>/buyer-fix</code>.</p></div>
  {foot(3)}
</section>

<section class="page">
  <div class="step"><div class="badge">3</div><div><h3>Tell it your idea</h3><p class="mute" style="margin:0">Type the command. Answer 5 simple questions.</p></div></div>
  <div class="chat">
    <div class="me"><code>/buyer-idea</code></div>
    <div class="ai"><b>5 questions:</b><br>1. What are you selling?<br>2. Who is it for? (2 to 4 kinds of person)<br>3. How much does it cost?<br>4. In which currency?<br>5. What do they get, and by when?</div>
    <div class="me">A 2-evening class that teaches cafe owners to make short AI videos. SGD 199. They finish with one video ready to post.</div>
  </div>

  <div class="step" style="margin-top:18px"><div class="badge">4</div><div><h3>Meet your 100 buyers</h3><p class="mute" style="margin:0">Type the command. Then wait a few minutes while they read your pitch.</p></div></div>
  <div class="chat">
    <div class="me"><code>/buyer-panel</code></div>
    <div class="ai">Dealing 100 different buyers...<br>Each one has an age, a budget, a mood and a worry.</div>
  </div>
  <div class="two">
    <div class="card"><div class="k">just want a peek?</div><p style="margin:4px 0 0">Say <b>"use 20 buyers"</b>. It is faster and uses less.</p></div>
    <div class="card"><div class="k">it asks to run Python?</div><p style="margin:4px 0 0">Say <b>yes</b>. That is the counting script. It never goes online.</p></div>
  </div>
  {foot(4)}
</section>

<section class="page">
  <div class="step"><div class="badge">5</div><div><h3>Read the result</h3><p class="mute" style="margin:0">Look at the reasons first. The score comes second.</p></div></div>
  <div class="note"><div class="k hand mute">Henry's class test</div>
    <div style="max-width:50mm;margin:0 auto">{dots(100, 2)}</div>
    <div style="text-align:center"><span class="n serif" style="font-size:26pt;font-weight:900">2 of 100</span> would buy</div>
  </div>
  <h3>Why the other 98 said no</h3>
  <div class="chips" style="margin-bottom:0"><span>No proof it works for me</span><span>Costs too much</span><span>No time</span><span>Free options exist</span></div>
  <div class="step" style="margin-top:18px"><div class="badge">6</div><div><h3>Fix it, then test again</h3><p class="mute" style="margin:0">Type <code>/buyer-fix</code>. It suggests changes. You pick only ones you can really offer.</p></div></div>
  <div class="ba">
    <div class="box">{dots(100, 2)}<div class="n">2</div><span class="small mute">before</span></div>
    <div class="arrowbig">→</div>
    <div class="box win">{dots(100, 6)}<div class="n coral">6</div><span class="small mute">after: refund, free demo, clear result</span></div>
  </div>
  <div class="callout"><b>The real next step:</b> ask 5 real people about your new offer. Count who pays, not who says "sounds good".</div>
  <p class="sig serif" style="font-weight:900;font-size:18pt;margin:6px 0 0">Henry Chua<span class="coral">.</span></p>
  {foot(5)}
</section>
</body></html>'''
open("guide.html", "w").write(H)
print("ok")
