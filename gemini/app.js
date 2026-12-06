const I18N = {
  en: {
    brand: "VaakFlow", tagline: "Voice-driven agentic workflows - Tamil + English",
    heroTitle: "Speak a task. VaakFlow builds the workflow.",
    heroLead: "A vernacular voice-driven multi-step agentic workflow automation platform. Describe a business task in Tamil or English and Gemini designs the trigger, decisions, actions and escalation flow.",
    chip1: "Tamil voice input", chip2: "Gemini agents", chip3: "Multi-step flows",
    keyLabel: "Gemini API key (browser session only)", goalLabel: "Describe the workflow you need",
    voice: "Speak", generate: "Build workflow", resultTitle: "Generated agentic workflow",
    resultEmpty: "Your generated workflow will appear here.",
    f1t: "Voice first", f1: "Browser speech recognition captures Tamil or English instructions hands-free.",
    f2t: "Agentic steps", f2: "Gemini produces trigger, classification, decision, action and escalation steps as a structured flow.",
    f3t: "No login barrier", f3: "Reviewers open the public URL and test the workflow instantly."
  },
  ta: {
    brand: "வாக்ஃப்ளோ", tagline: "குரல் இயக்க Agentic பணிப்பாய்வு · தமிழ் + ஆங்கிலம்",
    heroTitle: "பணியைப் பேசுங்கள். வாக்ஃப்ளோ பாய்வை உருவாக்கும்.",
    heroLead: "தமிழ் மொழி முதலான, குரல் இயக்க பல-படிagentic பணிப்பாய்வு தளம். ஒரு வணிகப் பணியைத் தமிழ் அல்லது ஆங்கிலத்தில் கூறுங்கள்; Gemini தூண்டுதல், முடிவு, செயல் மற்றும் அதிகாரிக்கு அறிவிப்பு ஆகியவற்றை வடிவமைக்கும்.",
    chip1: "தமிழ் குரல் உள்ளீடு", chip2: "Gemini agents", chip3: "பல-படி பாய்வு",
    keyLabel: "Gemini API கீ (இந்த உலாவியில் மட்டும்)", goalLabel: "தேவையான பணிப்பாய்வை விவரிக்கவும்",
    voice: "பேசுங்கள்", generate: "பாய்வை உருவாக்கு", resultTitle: "உருவாக்கப்பட்ட agentic பாய்வு",
    resultEmpty: "உருவாக்கப்பட்ட பாய்வு இங்கே தோன்றும்.",
    f1t: "குரல் முதலில்", f1: "உலாவி பேச்சு அங்கீகாரம் தமிழ் அல்லது ஆங்கில வழிமுறைகளைக் கைகள் இல்லாமல் பெறுகிறது.",
    f2t: "Agentic படிகள்", f2: "Gemini தூண்டுதல், வகைப்பாடு, முடிவு, செயல், எச்சரிக்கை ஆகியவற்றை கட்டமைத்த பாய்வாக உருவாக்குகிறது.",
    f3t: "உள்நுழைவு இல்லை", f3: "விமர்சகர்கள் பொது இணைப்பைத் திறந்து உடனே சோதிக்கலாம்."
  }
};

let lang = localStorage.getItem('vaakflow-lang') || 'en';
const $ = (id) => document.getElementById(id);
$('apiKey').value = sessionStorage.getItem('vaakflow-key') || '';

function applyLang() {
  document.documentElement.lang = lang === 'ta' ? 'ta' : 'en';
  document.querySelectorAll('[data-i18n]').forEach((el) => {
    const k = el.getAttribute('data-i18n');
    if (I18N[lang][k]) el.textContent = I18N[lang][k];
  });
  $('langBadge').textContent = lang === 'ta' ? 'TA' : 'EN';
  localStorage.setItem('vaakflow-lang', lang);
}
$('langBtn').addEventListener('click', () => { lang = lang === 'en' ? 'ta' : 'en'; applyLang(); });
applyLang();
$('apiKey').addEventListener('change', () => sessionStorage.setItem('vaakflow-key', $('apiKey').value.trim()));

$('voiceBtn').addEventListener('click', () => {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) { $('status').textContent = 'Speech recognition not supported in this browser.'; return; }
  const r = new SR();
  r.lang = lang === 'ta' ? 'ta-IN' : 'en-US';
  r.interimResults = false;
  r.onresult = (e) => { $('goal').value = e.results[0][0].transcript; $('status').textContent = 'Voice captured.'; };
  r.onerror = (e) => { $('status').textContent = 'Voice error: ' + e.error; };
  r.start();
  $('status').textContent = lang === 'ta' ? 'கேட்கிறது…' : 'Listening…';
});

function esc(s) { return String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }
function format(t) {
  return esc(t).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>')
    .replace(/^### (.+)$/gm,'<h3>$1</h3>').replace(/^## (.+)$/gm,'<h2>$1</h2>')
    .replace(/^[-•] (.+)$/gm,'• $1');
}

async function generate() {
  const key = $('apiKey').value.trim();
  const goal = $('goal').value.trim();
  if (!key) { $('status').textContent = lang === 'ta' ? 'Gemini API கீ உள்ளிடவும்.' : 'Enter your Gemini API key.'; return; }
  if (!goal) { $('status').textContent = lang === 'ta' ? 'பணியை விவரிக்கவும்.' : 'Describe the workflow.'; return; }
  sessionStorage.setItem('vaakflow-key', key);
  $('generateBtn').disabled = true;
  $('status').textContent = lang === 'ta' ? 'Gemini பாய்வை உருவாக்குகிறது…' : 'Gemini is designing the workflow…';
  const instruction = lang === 'ta'
    ? 'நீங்கள் VaakFlow, ஒரு தமிழ் மொழி குரல் இயக்க agentic பணிப்பாய்வு வடிவமைப்பாளர். பயனரின் கூற்றிலிருந்து ஒரு பல-படி பணிப்பாய்வை உருவாக்கவும். தலைப்பு, Trigger, Voice input, Classification, Decision, Action, Escalation, Output என்ற பிரிவுகளில் தமிழில் எழுதவும். ஒவ்வொரு படிக்கும் செயலையும் குறிப்பிடவும். Gemini Enterprise / Google Cloud பயன்பாட்டைக் குறிப்பிடவும். மனித மேற்பார்வை தேவை எனவும் கூறவும்.'
    : 'You are VaakFlow, a vernacular voice-driven agentic workflow designer on Gemini Enterprise and Google Cloud. Convert the user request into a clear multi-step workflow with sections: Title, Trigger, Voice input, Classification, Decision, Action, Escalation, Output. Give concrete actions for each step and note that human oversight is required.';
  try {
    const res = await fetch('https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=' + encodeURIComponent(key), {
      method: 'POST', headers: {'Content-Type':'application/json'},
      body: JSON.stringify({ contents:[{role:'user',parts:[{text:instruction+'\n\nRequest: '+goal}]}], generationConfig:{temperature:0.6,maxOutputTokens:1000} })
    });
    const data = await res.json();
    const text = data?.candidates?.[0]?.content?.parts?.map(p=>p.text||'').join('') || data?.error?.message || JSON.stringify(data);
    $('result').innerHTML = format(text);
    $('status').textContent = lang === 'ta' ? 'முடிந்தது.' : 'Done.';
  } catch (e) {
    $('status').textContent = 'Error: ' + e.message;
    $('result').textContent = e.message;
  } finally { $('generateBtn').disabled = false; }
}
$('generateBtn').addEventListener('click', generate);
