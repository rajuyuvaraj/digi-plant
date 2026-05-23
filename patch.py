import json
import re

path = r'd:\project\digiplant\index.html'
with open(path, 'r', encoding='utf-8') as f:
    orig_text = f.read()

text = orig_text[:]

# 1. Remove all localStorage usage
text = re.sub(r'function save\(\)\{try\{localStorage\.setItem\([^\}]+\}catch\(e\)\{\}\}', 'function save(){}', text)
text = re.sub(r'try\{const s\=JSON\.parse\(localStorage\.getItem[^\}]+\}catch\(e\)\{\}', '', text)

# 2. Fix ctx.roundRect() fallback
replacement_roundRect = '''if(ctx.roundRect){ctx.roundRect(0,0,W,H,4);}else{ctx.beginPath();ctx.moveTo(4,0);ctx.lineTo(W-4,0);ctx.arcTo(W,0,W,4,4);ctx.lineTo(W,H-4);ctx.arcTo(W,H,W-4,H,4);ctx.lineTo(4,H);ctx.arcTo(0,H,0,H-4,4);ctx.lineTo(0,4);ctx.arcTo(0,0,4,0,4);ctx.closePath();}'''
text = text.replace('ctx.roundRect(0,0,W,H,4);', replacement_roundRect)

# 3. Fix multiple role='main' violation
text = text.replace('<div id="received" role="main"', '<div id="received"')
text = text.replace('<div class="screen" id="s2" role="main">', '<div class="screen" id="s2">')
text = text.replace('<div class="screen" id="s3" role="main">', '<div class="screen" id="s3">')
text = text.replace('<div class="screen" id="s4" role="main">', '<div class="screen" id="s4">')

goto_replacement = '''function goto(step){
  if(step===3 && state.elements.length===0){
    updateHint('Place at least one element on your planet first!');
    return;
  }
  document.getElementById('s'+currentStep).classList.remove('active');
  document.getElementById('s'+currentStep).removeAttribute('role');
  currentStep=step;
  document.getElementById('s'+step).classList.add('active');
  document.getElementById('s'+step).setAttribute('role', 'main');
  for(let i=1;i<=4;i++){const d=document.getElementById('d'+i);d.className='sdot';if(i<step)d.classList.add('done');if(i===step)d.classList.add('active')}'''
text = re.sub(r'function goto\(step\)\{[\s\S]*?for\(let i=1;i<=4;i\+\+\)\{const d=document.getElementById\(\'d\'\+i\)[^\}]+\}', goto_replacement, text)

text = text.replace('const v=document.getElementById(\'received\'); v.classList.add(\'show\');', 'const v=document.getElementById(\'received\'); v.classList.add(\'show\'); v.setAttribute(\'role\', \'main\'); document.getElementById(\'s4\').removeAttribute(\'role\');')

# 4. Add element count guard
after_closest = '''if(state.elements.length>=30){
    updateHint('Planet is full! Remove an element to add more.');
    return;
  }'''
text = text.replace('if(!selectedPick){updateHint(\'← Pick an element first\');return}', f'if(!selectedPick){{updateHint(\'← Pick an element first\');return}}\n  {after_closest}')

update_count_rep = '''function updateCount(){
  document.getElementById('cnt').textContent=state.elements.length;
  const pickerInner = document.querySelector('.picker-inner');
  if(state.elements.length>=30){
    pickerInner.style.opacity='0.4';
    pickerInner.style.pointerEvents='none';
  } else {
    pickerInner.style.opacity='1';
    pickerInner.style.pointerEvents='auto';
  }
}'''
text = re.sub(r'function updateCount\(\)\{document\.getElementById\(\'cnt\'\)\.textContent=state\.elements\.length\}', update_count_rep, text)

# 6. Mood selector functional
mood_css = '''/* ── MOODS ── */
.mood-warm .recv-name, .mood-warm .prev-name { background: linear-gradient(135deg, var(--gold), var(--gold-l)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.mood-warm .recv-msg, .mood-warm .prev-msg { font-style: italic; }
.mood-playful { border: 2px dotted #ff79c6 !important; }
.mood-playful .recv-name, .mood-playful .prev-name { font-weight: 800; color: #ff79c6; }
.mood-poetic { border-color: #6272a4 !important; box-shadow: 0 0 20px rgba(98, 114, 164, 0.5); }
.mood-poetic .recv-name, .mood-poetic .prev-name { color: #bd93f9; text-shadow: 0 0 8px rgba(189,147,249,0.6); }
'''
text = text.replace('/* Confetti */', mood_css + '\n/* Confetti */')
text = text.replace('<div class="recv-card">', '<div class="recv-card" id="giftCard">')
show_recv_replacement = '''const{to,body,from,mood}=state.message;
  document.getElementById('recvName').textContent=to||'You';
  document.getElementById('recvMsg').textContent=body?`"${body}"`:'' ;
  document.getElementById('recvFrom').textContent=from?`— with love from ${from}`:'';
  document.getElementById('recvElems').innerHTML=state.elements.map(e=>`<span>${e.emoji}</span>`).join('');
  const gc=document.getElementById('giftCard');
  if(gc) { gc.className = 'recv-card ' + (mood?'mood-'+mood:'mood-warm'); }'''
text = re.sub(r'const\{to,body,from\}=state\.message;[\s\S]*?document\.getElementById\(\'recvElems\'\)\.innerHTML=state\.elements\.map\(e=>`<span>\$\{e\.emoji\}</span>`\)\.join\(\'\'\);', show_recv_replacement, text)

# 7. Send Your Planet button
text = text.replace('<button class="btn" onclick="sendPlanet()" style="background:linear-gradient(135deg,rgba(200,164,90,.2),rgba(200,164,90,.06))">✦ Send Your Planet</button>', '<button class="btn" onclick="sendPlanet()" id="sendBtn" style="background:linear-gradient(135deg,rgba(200,164,90,.2),rgba(200,164,90,.06))">Copy Link & Share 🔗</button>')
send_planet_rep = '''function sendPlanet(){
  launchConfetti();
  const url=document.getElementById('shareUrl').dataset.url;
  if(url) navigator.clipboard.writeText(url);
  const btn = document.getElementById('sendBtn');
  if(btn){
    const orig = btn.innerHTML;
    btn.innerHTML = '✓ Copied!';
    setTimeout(()=>btn.innerHTML=orig, 2000);
  }
}'''
text = re.sub(r'function sendPlanet\(\)\{[\s\S]*?requestAnimationFrame\(\(\)=>{const c=document\.getElementById\(\'sentGlobe\'\);if\(c\)drawGlobe\(c,globeRot\.y,globeRot\.x,state\.elements\)}\);\n\}', send_planet_rep, text)

# 8. Personalized screenshot filename
text = text.replace("'my-planet.png'", "`planet-for-${state.message.to || 'someone'}.png`")

# 9. Editor panel mobile responsive
media_query = '''@media(max-width:767px) {
  #editorPanel {
    top: auto; right: 0; bottom: 0; left: 0; width: 100%; border-left: none; border-top: 1px solid var(--border-gold); transform: translateY(100%); max-height: 50vh; padding-top: 30px;
  }
  #editorPanel.open { transform: translateY(0); }
  #editorPanel::before { content: ''; position: absolute; top: 10px; left: 50%; transform: translateX(-50%); width: 40px; height: 4px; background: rgba(255,255,255,0.2); border-radius: 4px; }
}'''
text = text.replace('/* Responsive */', '/* Responsive */\n'+media_query)


# 10. Ctrl btn size
text = text.replace('.ctrl-btn{display:flex;align-items:center;justify-content:center;width:28px;height:28px;', '.ctrl-btn{display:flex;align-items:center;justify-content:center;width:44px;height:44px;')

# 11. Preconnect
preconnect = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
text = text.replace('<link href="https://fonts.googleapis.com/css2', preconnect + '\n<link href="https://fonts.googleapis.com/css2')

# 12. Empty state on decorate screen
globe_hint = '<div class="globe-hint" id="globeHint">Select an element to place</div>'
empty_hint = '<div id="globeEmptyHint" style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);font-size:12px;color:rgba(200,164,90,0.8);pointer-events:none;z-index:5;text-align:center;animation: pulse 2s infinite;">✨ Tap a category, then click the globe to place</div>'
text = text.replace('/* Globe hint */', '@keyframes pulse { 0%, 100% { opacity: 0.7; } 50% { opacity: 1; } }\n/* Globe hint */')
text = text.replace(globe_hint, globe_hint + '\n        ' + empty_hint)

# hide when placed
update_count_rep2 = '''function updateCount(){
  document.getElementById('cnt').textContent=state.elements.length;
  const pickerInner = document.querySelector('.picker-inner');
  if(state.elements.length>=30){
    pickerInner.style.opacity='0.4';
    pickerInner.style.pointerEvents='none';
  } else {
    pickerInner.style.opacity='1';
    pickerInner.style.pointerEvents='auto';
  }
  const emptyHint = document.getElementById('globeEmptyHint');
  if(emptyHint) emptyHint.style.display = state.elements.length === 0 ? 'block' : 'none';
}'''
text = text.replace(update_count_rep, update_count_rep2)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
print('Done!')
