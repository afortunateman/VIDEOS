"""A stand-in for the e-Filing portal, used only by the tests.

It copies the shape of the real flow (PAN step -> secure-access checkbox + password step ->
dashboard -> Pending Actions -> e-Proceedings -> View Notices) so the helper can be tested
end to end without touching the real site.
"""
import secrets

from fastapi import Cookie, FastAPI, HTTPException, Response
from fastapi.responses import HTMLResponse, JSONResponse

USERS = {
    "ABCDE1234F": {"password": "Right#123", "otp": False},
    "OTPPP1234P": {"password": "Right#123", "otp": True},   # higher-security account
    "WRONG1234W": {"password": "Other#123", "otp": False},
}
SESSIONS: dict[str, str] = {}
PDF = b"%PDF-1.4\n1 0 obj<<>>endobj\ntrailer<<>>\n%%EOF"

NOTICES = {
    "ABCDE1234F": [{
        "proceedingName": "Assessment Proceedings u/s 143(3)", "assessmentYear": "2024", "proceedingStatus": "Open",
        "noticeList": [
            {"noticeId": 11, "documentIdentificationNumber": "ITBA/AST/S/143(2)/2025-26/1081234567(1)",
             "noticeSection": "143(2)", "issuedOn": "15-Nov-2025", "responseDueDate": 1767205800000,  # 01-Jan-2026 IST
             "description": "Notice for scrutiny"},
            {"noticeId": 12, "documentIdentificationNumber": "ITBA/AST/F/142(1)/2025-26/1089999999(1)",
             "noticeSection": "142(1)", "issuedOn": "01-Dec-2025", "responseDueDate": "2025-12-20",
             "pdfUrl": "/iec/api/notice/12/pdf"},
        ]}],
}

app = FastAPI()


def _user(sess):
    pan = SESSIONS.get(sess or "")
    if not pan:
        raise HTTPException(401, "session expired")
    return pan


@app.post("/iec/loginapi/precheck")
def precheck(body: dict):
    u = USERS.get(body.get("pan", ""))
    return {"exists": bool(u), "otp": bool(u and u["otp"])}


@app.post("/iec/loginapi/login")
def login(body: dict, response: Response):
    u = USERS.get(body.get("pan", ""))
    if not u or u["password"] != body.get("password"):
        return JSONResponse({"error": "Invalid Password"}, status_code=401)
    sid = secrets.token_hex(8)
    SESSIONS[sid] = body["pan"]
    response.set_cookie("sess", sid, httponly=True)
    return {"ok": True}


@app.get("/iec/api/eproceedings")
def eproceedings(sess: str | None = Cookie(default=None)):
    return {"messages": [], "proceedings": NOTICES.get(_user(sess), [])}


@app.get("/iec/api/worklist")
def worklist(sess: str | None = Cookie(default=None)):
    _user(sess)
    return {"items": [{"id": 1, "title": "Verify ITR", "status": "Pending"}]}


@app.get("/iec/api/notice/{nid}/pdf")
def notice_pdf(nid: int, sess: str | None = Cookie(default=None)):
    _user(sess)
    return Response(PDF, media_type="application/pdf",
                    headers={"Content-Disposition": f"attachment; filename=notice-{nid}.pdf"})


@app.post("/iec/api/logout")
def logout(response: Response, sess: str | None = Cookie(default=None)):
    SESSIONS.pop(sess or "", None)
    response.delete_cookie("sess")
    return {"ok": True}


PAGE = r"""<!DOCTYPE html><html><head><title>e-Filing (mock)</title>
<style>.card{border:1px solid #ccc;margin:8px;padding:8px} .menu{display:none} .menu.open{display:block}</style></head>
<body><div id="app"></div>
<script>
const $ = (h) => { document.getElementById('app').innerHTML = h; };
const api = (url, opts={}) => fetch(url, Object.assign({headers:{'Content-Type':'application/json'}}, opts));
let pan = '';
async function route() {
  const h = location.hash || '#/login';
  if (h === '#/login') return loginStep1();
  if (h.startsWith('#/dashboard')) {
    const r = await api('/iec/api/worklist');
    if (r.status === 401) { location.hash = '#/login'; return; }
    const nav = `<nav><button id="pa" onclick="document.getElementById('m').classList.toggle('open')">Pending Actions</button>
      <div id="m" class="menu"><a href="#/dashboard/eproceeding">e-Proceedings</a> <a href="#/dashboard/worklist">Worklist</a></div>
      <a href="#" onclick="logout();return false">Log Out</a></nav>`;
    if (h === '#/dashboard') return $(nav + '<h1>Welcome</h1>');
    if (h === '#/dashboard/worklist') { const d = await r.json(); return $(nav + '<h2>Worklist</h2>' + d.items.map(i => `<div class="card">${i.title}</div>`).join('')); }
    if (h.startsWith('#/dashboard/eproceeding')) {
      const d = await (await api('/iec/api/eproceedings')).json();
      const m = h.match(/eproceeding\/(\d+)/);
      if (!m) return $(nav + '<h2>e-Proceedings</h2>' + d.proceedings.map((p, i) =>
        `<mat-card class="card"><b>${p.proceedingName}</b> AY ${p.assessmentYear}-${(p.assessmentYear%100)+1}
         <button onclick="location.hash='#/dashboard/eproceeding/${i}'">View Notices</button></mat-card>`).join(''));
      const p = d.proceedings[+m[1]];
      return $(nav + `<button onclick="history.back()">Back</button><h2>${p.proceedingName}</h2>` + p.noticeList.map(n =>
        `<mat-card class="card">DIN: ${n.documentIdentificationNumber}<br>Section ${n.noticeSection}<br>Issued on ${n.issuedOn}
         <a href="/iec/api/notice/${n.noticeId}/pdf" download>View Notice</a></mat-card>`).join(''));
    }
  }
}
function loginStep1() {
  $(`<label>Enter your User ID</label><input id="panAdhaarUserId"><button id="c1">Continue</button><div id="err"></div>`);
  document.getElementById('c1').onclick = async () => {
    pan = document.getElementById('panAdhaarUserId').value;
    const d = await (await api('/iec/loginapi/precheck', {method:'POST', body: JSON.stringify({pan})})).json();
    if (!d.exists) { document.getElementById('err').textContent = 'PAN does not exist'; return; }
    if (d.otp) return $(`<p>Enter the OTP sent to your Aadhaar-linked mobile</p><input id="otpField">`);
    $(`<input type="checkbox" id="passwordCheckBox"><label for="passwordCheckBox">Please confirm your secure access message</label>
       <input type="password" id="loginPasswordField"><button id="c2">Continue</button><div id="err"></div>`);
    document.getElementById('c2').onclick = async () => {
      if (!document.getElementById('passwordCheckBox').checked) { document.getElementById('err').textContent = 'Confirm secure access message'; return; }
      const r = await api('/iec/loginapi/login', {method:'POST', body: JSON.stringify({pan, password: document.getElementById('loginPasswordField').value})});
      if (r.ok) location.hash = '#/dashboard'; else document.getElementById('err').textContent = (await r.json()).error;
    };
  };
}
async function logout() { await api('/iec/api/logout', {method:'POST'}); location.hash = '#/login'; }
window.onhashchange = route; route();
</script></body></html>"""


@app.get("/iec/foservices/", response_class=HTMLResponse)
def spa():
    return PAGE
