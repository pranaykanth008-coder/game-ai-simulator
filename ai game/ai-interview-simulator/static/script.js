// Lightweight frontend logic for interview flow
let state = {running:false, timer:0, timerId:null, questionsAsked:0, mode:'cycle'};

const messages = document.getElementById('messages');
const answerInput = document.getElementById('answerInput');
const submitBtn = document.getElementById('submitBtn');
const startBtn = document.getElementById('startBtn');
const restartBtn = document.getElementById('restartBtn');
const modeSelect = document.getElementById('modeSelect');
const categorySelect = document.getElementById('categorySelect');
const timerEl = document.getElementById('timer');
const roundEl = document.getElementById('round');
const scoreEl = document.getElementById('score');
const categoryLabel = document.getElementById('category-label');
const progressFill = document.getElementById('progressFill');
const feedbackArea = document.getElementById('feedbackArea');
const themeToggle = document.getElementById('themeToggle');

async function api(path, opts={}){
  const res = await fetch(path, Object.assign({headers:{'Content-Type':'application/json'}}, opts));
  return res.json();
}

function appendMessage(payload, who='ai'){
  const d = document.createElement('div'); d.className='msg '+who;
  if (who === 'ai' && payload && typeof payload === 'object' && payload.text) {
    const textEl = document.createElement('div');
    textEl.textContent = payload.text;
    d.appendChild(textEl);
    if (payload.code) {
      const codeEl = document.createElement('pre');
      codeEl.className = 'code-block';
      codeEl.textContent = payload.code;
      d.appendChild(codeEl);
    }
  } else {
    d.textContent = payload;
  }
  messages.appendChild(d);
  messages.scrollTop = messages.scrollHeight;
}

function startTimer(sec, onExpire){
  clearInterval(state.timerId);
  state.timer = sec; timerEl.textContent = sec;
  state.timerId = setInterval(()=>{
    state.timer--;
    timerEl.textContent = state.timer;
    if(state.timer<=0){ clearInterval(state.timerId); onExpire(); }
  },1000);
}

async function fetchQuestion(){
  const q = await api('/api/question');
  categoryLabel.textContent = (q.category || 'Unknown').charAt(0).toUpperCase() + (q.category || 'Unknown').slice(1);
  appendMessage(q, 'ai');
  startTimer(q.time || 60, ()=>{ appendMessage('Time up! auto-submitting...','ai'); submitAnswer(); });
}

async function submitAnswer(){
  const text = answerInput.value.trim();
  if(!text) return appendMessage('Please write an answer.','ai');
  appendMessage(text,'user'); answerInput.value='';
  clearInterval(state.timerId);
  const res = await api('/api/answer', {method:'POST', body: JSON.stringify({answer:text})});
  // update UI
  scoreEl.textContent = res.total_score || 0;
  state.questionsAsked = res.questions_asked || state.questionsAsked + 1;
  roundEl.textContent = state.questionsAsked;
  categoryLabel.textContent = (res.current_category || 'Unknown').charAt(0).toUpperCase() + (res.current_category || 'Unknown').slice(1);
  // show feedback
  feedbackArea.innerHTML = '<strong>'+res.feedback.summary+'</strong><br>' + res.feedback.tips.map(t=>'<div>- '+t+'</div>').join('');
  // progress bar
  progressFill.style.width = Math.min(100, (res.total_score||0)/2) + '%';
  // next question (infinite)
  setTimeout(fetchQuestion, 900);
}

startBtn.addEventListener('click', async ()=>{
  state.mode = modeSelect.value;
  const payload = {mode: state.mode};
  if (state.mode === 'single') {
    payload.category = categorySelect.value;
  }
  await api('/api/start',{method:'POST',body:JSON.stringify(payload)});
  messages.innerHTML=''; feedbackArea.innerHTML=''; scoreEl.textContent=0; roundEl.textContent=0; progressFill.style.width='0%'; categoryLabel.textContent = '-';
  state.questionsAsked = 0;
  submitBtn.disabled = false;
  answerInput.disabled = false;
  const msg = state.mode === 'cycle' ? '🔄 Round started! Categories cycle: Aptitude → HR → Technical → Coding. Infinite questions!' : '📍 Single category mode started with ' + categorySelect.value + '!';
  appendMessage(msg,'ai');
  fetchQuestion();
});

modeSelect.addEventListener('change', ()=>{
  if (modeSelect.value === 'single') {
    categorySelect.style.display = 'inline-block';
  } else {
    categorySelect.style.display = 'none';
  }
});

submitBtn.addEventListener('click', submitAnswer);
restartBtn.addEventListener('click', async ()=>{ await api('/api/restart',{method:'POST'}); messages.innerHTML=''; feedbackArea.innerHTML=''; scoreEl.textContent=0; roundEl.textContent=0; appendMessage('Interview restarted. Click Start to begin.'); });

themeToggle.addEventListener('click', ()=>{
  document.body.classList.toggle('dark'); themeToggle.textContent = document.body.classList.contains('dark') ? 'Light' : 'Dark';
});

// small helper: show initial message
appendMessage('Welcome! Choose a category and Start the interview.','ai');
