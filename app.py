import os
from datetime import datetime, timedelta, timezone

from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

IST = timezone(timedelta(hours=5, minutes=30))
STARTED = datetime.now(IST).strftime("%d %b %Y, %I:%M %p IST")
# Render sets RENDER_GIT_COMMIT automatically
VERSION = os.getenv("RENDER_GIT_COMMIT", "local")[:7]

STAGES = [
    ("Secret scan", "Gitleaks looks for leaked keys"),
    ("Tests", "pytest checks the app"),
    ("Docker build", "The app is packaged as an image"),
    ("Vulnerability scan", "Trivy checks the image"),
    ("Deploy", "Render publishes the new version"),
]

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AutoDeploy Dashboard</title>
<style>
body{margin:0;padding:32px 16px;background:#0f172a;color:#e2e8f0;font-family:system-ui,sans-serif}
main{max-width:640px;margin:auto}
h1{margin-bottom:4px}
.muted{color:#94a3b8}
.cards{display:flex;gap:12px;flex-wrap:wrap;margin:24px 0}
.card,li{background:#1e293b;border-radius:10px;padding:14px 16px}
.card{flex:1;min-width:160px}
.card b{display:block;margin-top:6px}
ol{padding:0;list-style-position:inside}
li{margin-bottom:8px;border-left:4px solid #38bdf8}
a{color:#38bdf8}
</style>
</head>
<body>
<main>
<h1>&#128640; AutoDeploy</h1>
<p class="muted">A CI/CD pipeline with security checks</p>
<div class="cards">
<div class="card">App status<b id="status">Checking...</b></div>
<div class="card">Version<b>{{ version }}</b></div>
<div class="card">Running since<b>{{ started }}</b></div>
</div>
<h2>Pipeline stages</h2>
<ol>
{% for name, text in stages %}<li><strong>{{ name }}</strong> <span class="muted">: {{ text }}</span></li>
{% endfor %}</ol>
<p><a href="https://github.com/VaishnaviPimparwar/autodeploy/actions">View pipeline runs</a> | <a href="/health">Health check</a></p>
</main>
<script>
const el = document.getElementById("status");
fetch("/health")
  .then(r => { if (!r.ok) throw new Error(); el.textContent = "\\u2705 Online"; })
  .catch(() => { el.textContent = "\\u274C Unreachable"; });
</script>
</body>
</html>"""


@app.get("/")
def home():
    return render_template_string(PAGE, version=VERSION, started=STARTED, stages=STAGES)


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
