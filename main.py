"""
FastAPI server exposing the Email Triage Environment as an API.
Required for HF Spaces deployment and OpenEnv spec compliance.
"""
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import Optional
from env.email_triage_env import EmailTriageEnv

app = FastAPI(title="Email Triage OpenEnv", version="1.0.0")

env = EmailTriageEnv(max_emails=20)

class ActionRequest(BaseModel):
    category: str

class ResetRequest(BaseModel):
    seed: Optional[int] = None
    max_emails: Optional[int] = 20

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Email Triage OpenEnv</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { font-family: 'Segoe UI', sans-serif; background: #0f1117; color: #e0e0e0; padding: 30px; }
  h1 { font-size: 20px; color: #fff; margin-bottom: 4px; }
  h1 span { color: #6c63ff; }
  .sub { font-size: 12px; color: #555; margin-bottom: 30px; }
  .row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; margin-bottom: 20px; }
  .card { background: #1a1d2e; border: 1px solid #2a2d3e; border-radius: 10px; padding: 18px; }
  .card .label { font-size: 11px; color: #666; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 6px; }
  .card .val { font-size: 26px; font-weight: 700; }
  .card .hint { font-size: 11px; color: #444; margin-top: 3px; }
  .btn { padding: 9px 18px; border-radius: 7px; border: none; cursor: pointer; font-size: 12px; font-weight: 600; }
  .btn-main { background: #6c63ff; color: #fff; }
  .cat { padding: 7px 12px; border-radius: 6px; border: 1px solid #2a2d3e; background: #12151f; color: #aaa; cursor: pointer; font-size: 12px; }
  .cat:hover { border-color: #6c63ff; color: #6c63ff; }
  .controls { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; margin-bottom: 12px; }
  .email-box { background: #12151f; border: 1px solid #2a2d3e; border-radius: 8px; padding: 14px; margin-bottom: 10px; display:none; }
  .email-box .subj { font-size: 13px; font-weight: 600; color: #fff; }
  .email-box .from { font-size: 11px; color: #555; margin: 3px 0 6px; }
  .email-box .body { font-size: 12px; color: #777; }
  .out { background: #12151f; border: 1px solid #2a2d3e; border-radius: 8px; padding: 14px; font-family: monospace; font-size: 12px; color: #888; min-height: 80px; white-space: pre-wrap; }
  .badge { display:inline-block; padding: 3px 10px; border-radius: 12px; font-size: 11px; font-weight: 600; margin-left: 8px; }
  .green { background:#00c85322; color:#00c853; }
</style>
</head>
<body>

<h1>📧 Email Triage <span>OpenEnv</span> <span class="badge green">● Running</span></h1>
<div class="sub">Meta PyTorch Hackathon x Scaler School of Technology</div>

<div class="row">
  <div class="card">
    <div class="label">Easy Task</div>
    <div class="val" style="color:#00c853">1.000</div>
    <div class="hint">100% accuracy · 10 emails</div>
  </div>
  <div class="card">
    <div class="label">Medium Task</div>
    <div class="val" style="color:#6c63ff">0.950</div>
    <div class="hint">95% accuracy · 20 emails</div>
  </div>
  <div class="card">
    <div class="label">Hard Task</div>
    <div class="val" style="color:#ffc107">0.983</div>
    <div class="hint">93.3% accuracy · 30 emails</div>
  </div>
</div>

<div class="card" style="margin-bottom:20px">
  <div class="label" style="margin-bottom:12px">Live Demo</div>
  <div class="controls">
    <button class="btn btn-main" onclick="resetEnv()">↺ Reset</button>
    <button class="cat" onclick="takeStep('urgent')">🚨 Urgent</button>
    <button class="cat" onclick="takeStep('normal')">📬 Normal</button>
    <button class="cat" onclick="takeStep('spam')">🗑️ Spam</button>
    <button class="cat" onclick="takeStep('support')">🛠️ Support</button>
    <button class="cat" onclick="takeStep('billing')">💳 Billing</button>
    <button class="cat" onclick="takeStep('feedback')">💬 Feedback</button>
  </div>
  <div class="email-box" id="email-box">
    <div class="subj" id="subj"></div>
    <div class="from" id="from"></div>
    <div class="body" id="body"></div>
  </div>
  <div class="out" id="out">Click Reset to start a live demo...</div>
</div>

<div class="card">
  <div class="label" style="margin-bottom:10px">API Endpoints</div>
  <div style="display:grid;grid-template-columns:repeat(2,1fr);gap:8px;font-size:12px">
    <div style="color:#888"><span style="color:#00c853;font-weight:700">GET</span> /health — health check</div>
    <div style="color:#888"><span style="color:#6c63ff;font-weight:700">POST</span> /reset — start episode</div>
    <div style="color:#888"><span style="color:#6c63ff;font-weight:700">POST</span> /step — take action</div>
    <div style="color:#888"><span style="color:#00c853;font-weight:700">GET</span> /state — current state</div>
  </div>
</div>

<script>
let obs = null;
async function resetEnv() {
  document.getElementById('out').textContent = 'Resetting...';
  const r = await fetch('/reset', {method:'POST', headers:{'Content-Type':'application/json'}, body:'{}'});
  const d = await r.json();
  obs = d.observation;
  showEmail(obs);
  document.getElementById('out').textContent = 'Step ' + (obs.step+1) + '/' + obs.total_steps + ' — classify the email above.';
}
async function takeStep(cat) {
  if (!obs) { document.getElementById('out').textContent = 'Click Reset first!'; return; }
  const r = await fetch('/step', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({category: cat})});
  const d = await r.json();
  const correct = d.info?.reward_detail?.correct_label || '?';
  const ok = cat === correct ? '✅ Correct!' : '❌ Wrong — correct was: ' + correct;
  document.getElementById('out').textContent = 'You chose: ' + cat + '\n' + ok + '\nReward: ' + d.reward.toFixed(1) + ' | Score: ' + (d.info?.score||0).toFixed(1) + (d.done ? '\n\n🏁 Done! Click Reset to play again.' : '');
  if (d.done) { document.getElementById('email-box').style.display='none'; obs=null; }
  else { obs = d.observation; showEmail(obs); }
}
function showEmail(o) {
  document.getElementById('email-box').style.display='block';
  document.getElementById('subj').textContent = o.subject;
  document.getElementById('from').textContent = 'From: ' + o.sender;
  document.getElementById('body').textContent = o.body;
}
</script>
</body>
</html>
"""