import os
from flask import Flask, render_template_string

PORT = int(os.environ.get("PORT", 10000))

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Pay To Vansh</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<style>
:root{
  --bg:#ffffff; --card:#f7f4ff; --line:#e6ddff;
  --purple:#7c3aed; --purple2:#a78bfa; --purpleDeep:#4c1d95;
  --txt:#201433; --dim:#8c82a3;
  --good:#16a34a; --bad:#dc2626;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{
  background:var(--bg); color:var(--txt);
  font-family:"Georgia","Times New Roman",serif;
  min-height:100%; overflow-x:hidden;
  padding-top:env(safe-area-inset-top,0px); padding-bottom:env(safe-area-inset-bottom,0px);
}
.screen{min-height:100vh; display:flex; flex-direction:column; align-items:center; justify-content:center; padding:24px; text-align:center}

#intro{position:fixed; inset:0; z-index:10; background:#060608; display:flex; flex-direction:column; align-items:center; justify-content:center; overflow:hidden}
.glowRing{position:absolute; width:260px; height:260px; border-radius:50%; border:1px solid rgba(167,139,250,.35); animation:ringPulse 2.4s ease-in-out infinite}
.glowRing.r2{width:360px; height:360px; animation-delay:.4s}
.glowRing.r3{width:460px; height:460px; animation-delay:.8s}
@keyframes ringPulse{0%,100%{opacity:.15; transform:scale(.96)}50%{opacity:.5; transform:scale(1.02)}}
.introLogo{position:relative; z-index:2; font-size:14px; letter-spacing:6px; color:#8c82a3; text-transform:uppercase; margin-bottom:14px; opacity:0; animation:fadeIn .8s ease forwards .4s}
.introTitle{position:relative; z-index:2; font-size:clamp(34px,10vw,56px); font-weight:700; background:linear-gradient(90deg,#fff,var(--purple2),#fff); background-size:200% auto; -webkit-background-clip:text; background-clip:text; color:transparent; animation:shine 3s linear infinite, fadeIn .8s ease forwards .8s; opacity:0}
@keyframes shine{to{background-position:200% center}}
@keyframes fadeIn{to{opacity:1}}
.bar{position:relative; z-index:2; width:220px; height:3px; background:#241b3a; border-radius:4px; margin-top:28px; overflow:hidden}
.bar i{display:block; height:100%; width:0%; background:linear-gradient(90deg,var(--purpleDeep),var(--purple2)); animation:fill 9.2s linear forwards}
@keyframes fill{to{width:100%}}
.introSub{position:relative; z-index:2; font:12px system-ui,sans-serif; color:var(--dim); margin-top:10px; letter-spacing:1px}

.badge{font:11px system-ui,sans-serif; letter-spacing:3px; color:var(--purple); border:1px solid var(--purple2); padding:6px 16px; border-radius:20px; text-transform:uppercase; margin-bottom:22px; background:var(--card)}
.payBtn{background:linear-gradient(90deg,var(--purpleDeep),var(--purple)); color:#fff; border:none; padding:18px 46px; border-radius:40px; font:700 17px Georgia,serif; cursor:pointer; box-shadow:0 14px 40px rgba(124,58,237,.3)}
.hint{margin-top:18px; font:12px system-ui,sans-serif; color:var(--dim)}

.card{background:var(--card); border:1px solid var(--line); border-radius:20px; padding:26px; width:100%; max-width:360px; box-shadow:0 10px 40px rgba(124,58,237,.08)}
.label{font:11px system-ui,sans-serif; letter-spacing:2px; color:var(--dim); text-transform:uppercase; margin-bottom:10px}
.amountInput{width:100%; background:#fff; border:1px solid var(--line); color:var(--purpleDeep); font:700 30px ui-monospace,monospace; text-align:center; border-radius:14px; padding:16px; margin-bottom:18px}
.amountInput:focus{outline:2px solid var(--purple2)}
.go{width:100%; background:linear-gradient(90deg,var(--purpleDeep),var(--purple)); color:#fff; border:none; padding:15px; border-radius:14px; font:700 16px Georgia,serif; cursor:pointer}
.err{color:var(--bad); font:12px system-ui,sans-serif; margin-top:10px; min-height:16px}

#qrBox{background:#fff; border:2px solid var(--purple2); border-radius:18px; padding:16px; margin:0 auto 20px; width:230px; height:230px; display:flex; align-items:center; justify-content:center}
.amt{font:700 34px ui-monospace,monospace; color:var(--purpleDeep); margin-bottom:6px}
.sub{font:13px system-ui,sans-serif; color:var(--dim); margin-bottom:4px}
.statusPill{display:inline-flex; align-items:center; gap:8px; background:#f0e9ff; color:var(--purple); border:1px solid var(--purple2); padding:8px 16px; border-radius:30px; font:12px system-ui,sans-serif; margin-top:18px}
.dot{width:7px; height:7px; border-radius:50%; background:var(--purple); animation:pulse 1.2s ease-in-out infinite}
@keyframes pulse{0%,100%{opacity:.4}50%{opacity:1}}
.timer{font:11px system-ui,sans-serif; color:var(--dim); margin-top:10px}
.quoteNote{margin-top:22px; border-left:2px solid var(--purple2); padding-left:12px; text-align:left; font:12px system-ui,sans-serif; color:var(--dim); max-width:320px; line-height:1.6}

#success{position:fixed; inset:0; z-index:12; background:rgba(255,255,255,.97); display:none; flex-direction:column; align-items:center; justify-content:center; overflow:hidden}
#success.on{display:flex}
.check{width:110px; height:110px; border-radius:50%; background:radial-gradient(circle at 35% 30%,#efe6ff,var(--purple2) 70%); display:flex; align-items:center; justify-content:center; font-size:56px; color:#fff; box-shadow:0 0 70px rgba(124,58,237,.35); animation:pop .6s ease, glow 1.4s ease-in-out infinite alternate}
@keyframes pop{from{transform:scale(.5); opacity:0}to{transform:scale(1); opacity:1}}
@keyframes glow{to{box-shadow:0 0 120px rgba(124,58,237,.55)}}
.successTitle{font:700 30px Georgia,serif; background:linear-gradient(90deg,var(--purpleDeep),var(--purple)); -webkit-background-clip:text; background-clip:text; color:transparent; margin-top:20px}
.successAmt{font:700 26px ui-monospace,monospace; color:var(--txt); margin-top:10px}
.successRow{font:13px system-ui,sans-serif; color:var(--dim); margin-top:6px}
.confetti{position:absolute; top:-20px; width:8px; height:14px; animation:fall linear forwards}
@keyframes fall{to{transform:translateY(110vh) rotate(720deg); opacity:.2}}

@media (prefers-reduced-motion: reduce){*{animation:none!important}}
</style>
</head>
<body>

<div id="intro">
  <div class="glowRing"></div>
  <div class="glowRing r2"></div>
  <div class="glowRing r3"></div>
  <div class="introLogo">Secure Payment Engine</div>
  <div class="introTitle">GATEWAY X</div>
  <div class="bar"><i></i></div>
  <div class="introSub">Initializing encrypted session...</div>
</div>

<div class="screen" id="entryScreen" style="display:none">
  <div class="badge">&#9733; Premium Checkout &#9733;</div>
  <button class="payBtn" id="payBtn">Pay To Vansh</button>
  <div class="hint">Tap to begin a secure payment</div>
</div>

<div class="screen" id="amountScreen" style="display:none">
  <div class="card">
    <div class="label">Enter Amount</div>
    <input type="number" inputmode="decimal" class="amountInput" id="amountInput" placeholder="&#8377; 0">
    <button class="go" id="amountGo">Generate QR</button>
    <div class="err" id="amountErr"></div>
  </div>
</div>

<div class="screen" id="qrScreen" style="display:none">
  <div id="qrBox"></div>
  <div class="amt" id="qrAmt"></div>
  <div class="sub" id="qrUpi"></div>
  <div class="statusPill"><span class="dot"></span><span id="statusText">Waiting for payment</span></div>
  <div class="timer" id="qrTimer"></div>
  <div class="quoteNote">
    Your payment will verify automatically.<br>
    Please pay the exact amount shown above.
  </div>
</div>

<div id="success">
  <div class="check">&#10003;</div>
  <div class="successTitle">Payment Received</div>
  <div class="successAmt" id="sAmt"></div>
  <div class="successRow" id="sUtr"></div>
  <div class="successRow" id="sOrder"></div>
</div>

<script>
const API_BASE = "https://mdxm85djgi.apps.bot-hosting.cloud";
const API_KEY  = "gwx_9PyzWZMTGD7fj26d0tsmJMGj7F2RpnFJ";
const UPI_ID   = "vanshx9@ybl";
const HOLDER_NAME = "Vansh";

const $=id=>document.getElementById(id);

setTimeout(()=>{
  $("intro").style.display = "none";
  $("entryScreen").style.display = "flex";
}, 10000);

$("payBtn").onclick = ()=>{
  $("entryScreen").style.display = "none";
  $("amountScreen").style.display = "flex";
  $("amountInput").focus();
};

let pollTimer = null;

$("amountGo").onclick = async ()=>{
  const amount = parseFloat($("amountInput").value);
  if(!amount || amount <= 0){
    $("amountErr").textContent = "Enter a valid amount.";
    return;
  }
  $("amountErr").textContent = "";
  $("amountGo").textContent = "Please wait...";

  const orderId = "WEB" + Date.now().toString(36).toUpperCase();

  try{
    const r = await fetch(`${API_BASE}/api/order`, {
      method: "POST",
      headers: { "Content-Type":"application/json", "X-API-Key": API_KEY },
      body: JSON.stringify({ order_id: orderId, amount: amount })
    });
    const j = await r.json();
    if(!r.ok){
      $("amountErr").textContent = j.error || "Could not create order.";
      $("amountGo").textContent = "Generate QR";
      return;
    }
    const finalOrderId = j.order_id || orderId;
    const finalAmount = j.amount ?? j.pay_amount ?? amount;
    showQr(finalOrderId, finalAmount);
  }catch(e){
    $("amountErr").textContent = "Network error: " + e.message;
    $("amountGo").textContent = "Generate QR";
  }
};

function showQr(orderId, amount){
  $("amountScreen").style.display = "none";
  $("qrScreen").style.display = "flex";

  const upiLink = `upi://pay?pa=${encodeURIComponent(UPI_ID)}&pn=${encodeURIComponent(HOLDER_NAME)}&am=${amount}&cu=INR`;
  $("qrBox").innerHTML = "";
  new QRCode($("qrBox"), { text: upiLink, width: 198, height: 198, colorDark: "#4c1d95" });

  $("qrAmt").textContent = "\u20b9" + amount;
  $("qrUpi").textContent = UPI_ID;

  let elapsed = 0;
  const expiry = 15 * 60;
  const timerEl = $("qrTimer");

  pollTimer = setInterval(async ()=>{
    elapsed += 5;
    const remain = Math.max(0, expiry - elapsed);
    const m = Math.floor(remain/60), s = remain%60;
    timerEl.textContent = `Expires in ${m}:${s.toString().padStart(2,'0')}`;
    if(remain <= 0){ clearInterval(pollTimer); $("statusText").textContent = "Expired"; return; }

    try{
      const r = await fetch(`${API_BASE}/api/verify/${orderId}`, { headers: { "X-API-Key": API_KEY } });
      const j = await r.json();
      if(j.status === "paid" || j.status === "completed" || j.status === "success"){
        clearInterval(pollTimer);
        showSuccess(amount, j.utr, orderId);
      }
    }catch(e){ /* ignore transient errors, keep polling */ }
  }, 5000);
}

function showSuccess(amount, utr, orderId){
  $("sAmt").textContent = "\u20b9" + amount;
  $("sUtr").textContent = "UTR: " + (utr || "-");
  $("sOrder").textContent = "Order: " + orderId;
  const box = $("success");
  box.classList.add("on");
  const cols = ["#7c3aed","#a78bfa","#4c1d95","#ede6ff"];
  for(let i=0;i<70;i++){
    const c = document.createElement("div");
    c.className = "confetti";
    c.style.left = Math.random()*100+"%";
    c.style.background = cols[i%cols.length];
    c.style.animationDuration = (2+Math.random()*2.5)+"s";
    c.style.animationDelay = (Math.random()*0.8)+"s";
    box.appendChild(c);
  }
}
</script>
</body>
</html>
"""


@app.get("/")
@app.get("/pay")
def pay_page():
    return render_template_string(PAGE)


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
