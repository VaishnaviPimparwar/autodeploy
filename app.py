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
<title>AutoDeploy | CI/CD Dashboard</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#f8fafc;color:#0f172a;font:15px/1.5 "Segoe UI",system-ui,sans-serif}
header{background:#0f172a;color:#fff;padding:28px 16px}
main,.wrap{max-width:760px;margin:auto}
main{padding:24px 16px}
h1{margin:0;font-size:26px}
header p{margin:4px 0 0;color:#cbd5e1}
h2{font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:#64748b;margin:28px 0 10px}
.cards{display:flex;gap:12px;flex-wrap:wrap}
.card,table,.tags span{background:#fff;border:1px solid #e2e8f0;border-radius:8px}
.card{flex:1;min-width:180px;padding:14px 16px}
.card small{display:block;color:#64748b}
.card b{font-size:16px}
table{width:100%;border-spacing:0}
td{padding:12px 16px;border-top:1px solid #e2e8f0;vertical-align:top}
tr:first-child td{border-top:0}
.tags{display:flex;gap:8px;flex-wrap:wrap}
.tags span{padding:4px 12px}
a{color:#2563eb;text-decoration:none;font-weight:600;margin-right:20px}
footer{margin-top:32px;color:#64748b;font-size:13px}
.ok{color:#15803d}.bad{color:#b91c1c}
</style>
</head>
<body>
<header><div class="wrap">
<h1>AutoDeploy</h1>
<p>Automated CI/CD pipeline with integrated security checks</p>
</div></header>
<main>
<div class="cards">
<div class="card"><small>Application status</small><b id="status">Checking...</b></div>
<div class="card"><small>Deployed version</small><b>{{ version }}</b></div>
<div class="card"><small>Running since</small><b>{{ started }}</b></div>
</div>
<h2>Pipeline workflow</h2>
<table>
{% for name, text in stages %}<tr><td>{{ loop.index }}</td><td><strong>{{ name }}</strong></td><td>{{ text }}</td></tr>
{% endfor %}</table>
<h2>Technology stack</h2>
<div class="tags">
{% for tool in ["Python", "Flask", "pytest", "Docker", "GitHub Actions", "Gitleaks", "Trivy", "Render"] %}<span>{{ tool }}</span>{% endfor %}
</div>
<h2>Resources</h2>
<a href="https://github.com/VaishnaviPimparwar/autodeploy">Source code</a>
<a href="https://github.com/VaishnaviPimparwar/autodeploy/actions">Pipeline runs</a>
<a href="/health">Health check</a>
<footer>Built by Vaishnavi Pimparwar</footer>
</main>
<script>
const el = document.getElementById("status");
fetch("/health")
  .then(r => { if (!r.ok) throw new Error(); el.textContent = "Operational"; el.className = "ok"; })
  .catch(() => { el.textContent = "Unreachable"; el.className = "bad"; });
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
