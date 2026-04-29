from flask import Flask, render_template_string, jsonify
import random, time

app = Flask(__name__)
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from flask import send_file
import os
players = [f'Player_{i}' for i in range(1,21)]
alerts = ['Speed Hack','Packet Spam','Teleport Movement','Macro Clicking','Latency Abuse']

HTML='''<!DOCTYPE html><html><head><title>CheatShield</title><style>
body{font-family:Arial;background:#0a0f1f;color:#fff;padding:20px;margin:0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.card{background:#151b34;padding:20px;border-radius:18px;box-shadow:0 8px 24px rgba(0,0,0,.35)}
.value{font-size:30px;font-weight:bold}.logs{height:260px;overflow:auto;white-space:pre-line}
small{color:#8ea2ff}</style></head><body>
<h1>🛡️ CheatShield Anti-Cheat Dashboard</h1>
<div style='margin-bottom:15px'><a href='/report' style='background:#2ecc71;color:#fff;padding:10px 14px;border-radius:10px;text-decoration:none'>📄 Export Security Report PDF</a></div><div class='grid'>
<div class='card'><small>Players Online</small><div class='value' id='players'></div></div>
<div class='card'><small>Threat Alerts</small><div class='value' id='threats'></div></div>
<div class='card'><small>Server Status</small><div class='value' id='status'></div></div>
<div class='card'><small>Detection Rate</small><div class='value' id='rate'></div></div>
<div class='card' style='grid-column:1/-1'><small>Live Security Logs</small><div class='logs' id='logs'></div></div>
</div>
<script>
async function load(){const r=await fetch('/stats');const d=await r.json();
for (const k of ['players','threats','status','rate']) document.getElementById(k).innerText=d[k];
document.getElementById('logs').innerText=d.logs.join('\n');}
setInterval(load,2000);load();
</script></body></html>'''

@app.route('/')
def home(): return render_template_string(HTML)

@app.route('/stats')
def stats():
    logs=[]
    for _ in range(6):
        p=random.choice(players)
        a=random.choice(alerts)
        risk=random.randint(60,99)
        logs.append(f'{p} -> {a} detected | Risk Score: {risk}%')
    return jsonify({
        'players': random.randint(120,350),
        'threats': random.randint(2,18),
        'status':'Protected',
        'rate': f"{random.randint(92,99)}%",
        'logs': logs
    })

@app.route('/report')
def report():
    file='CheatShield_Report.pdf'
    doc=SimpleDocTemplate(file)
    styles=getSampleStyleSheet()
    story=[]
    story.append(Paragraph('CheatShield Security Report', styles['Title']))
    story.append(Spacer(1,12))
    story.append(Paragraph('Server Status: Protected', styles['Normal']))
    story.append(Paragraph('Detection Rate: 97%', styles['Normal']))
    story.append(Paragraph('Threat Alerts: 5', styles['Normal']))
    story.append(Spacer(1,12))
    story.append(Paragraph('Recent Logs:', styles['Heading2']))
    for i in range(5):
        story.append(Paragraph(f'Player_{i+1} suspicious activity detected', styles['Normal']))
    doc.build(story)
    return send_file(file, as_attachment=True)

if __name__=='__main__':
    app.run(debug=True)
