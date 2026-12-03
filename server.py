import os
import json
import http.server
import socketserver
from urllib.parse import urlparse

from modules.static_validator import run_static_validation
from modules.attack_simulator import evaluate_attack_scenarios
from modules.ml_analyzer import run_ml_analysis
from modules.llm_advisor import generate_feedback

PORT = 8501

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Beekeeper | Honeypot Optimization Dashboard</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    :root {
      --bg: #0d1117;
      --card-bg: #161b22;
      --border: #30363d;
      --accent: #58a6ff;
      --accent-glow: rgba(88, 166, 255, 0.2);
      --green: #2ea043;
      --red: #f85149;
      --amber: #d29922;
      --text: #c9d1d9;
      --text-bright: #ffffff;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, monospace; }
    body { background-color: var(--bg); color: var(--text); padding: 24px; }
    .header { display: flex; justify-content: space-between; align-items: center; padding-bottom: 20px; border-bottom: 1px solid var(--border); }
    .header h1 { color: var(--text-bright); font-size: 24px; display: flex; align-items: center; gap: 10px; }
    .status-badge { background: #238636; color: white; padding: 4px 10px; border-radius: 12px; font-size: 12px; font-weight: bold; }
    .btn { background: #1f6feb; color: white; border: none; padding: 10px 20px; border-radius: 6px; cursor: pointer; font-weight: 600; transition: 0.2s; }
    .btn:hover { background: #388bfd; box-shadow: 0 0 12px var(--accent-glow); }
    .btn:disabled { background: #21262d; color: #8b949e; cursor: not-allowed; }
    
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px; margin-top: 24px; }
    .card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 8px; padding: 18px; }
    .card h3 { font-size: 14px; text-transform: uppercase; color: #8b949e; margin-bottom: 10px; letter-spacing: 0.5px; }
    .metric { font-size: 32px; font-weight: bold; color: var(--text-bright); }
    .metric.warn { color: var(--amber); }
    .metric.good { color: var(--green); }
    
    .charts-grid { display: grid; grid-template-columns: 2fr 1fr; gap: 16px; margin-top: 20px; }
    @media (max-width: 900px) { .charts-grid { grid-template-columns: 1fr; } }
    
    .report-box { background: #0d1117; border: 1px solid var(--border); border-radius: 6px; padding: 16px; color: #e6edf3; font-size: 13px; line-height: 1.6; max-height: 480px; overflow-y: auto; white-space: pre-wrap; font-family: Consolas, monospace; }
    .loader { display: none; margin-left: 10px; color: var(--accent); font-size: 14px; }
  </style>
</head>
<body>

  <div class="header">
    <div>
      <h1>🐝 Beekeeper AI <span style="font-size: 14px; color: #8b949e; font-weight: normal;">| Live Cowrie Optimization Framework</span></h1>
      <p style="font-size: 13px; color: #8b949e; margin-top: 4px;">Target: <code>127.0.0.1:2222</code> (Docker Container: <code>beekeeper_cowrie</code>)</p>
    </div>
    <div style="display: flex; align-items: center; gap: 12px;">
      <span class="status-badge" id="live-indicator">LIVE CONTAINER ACTIVE</span>
      <button class="btn" id="run-btn" onclick="executeAudit()">⚡ Run Full Audit Pipeline</button>
      <span class="loader" id="loader">Processing pipeline...</span>
    </div>
  </div>

  <div class="grid">
    <div class="card">
      <h3>Static Realism Score</h3>
      <div class="metric warn" id="realism-score">66.7%</div>
      <p style="font-size: 12px; color: #8b949e; margin-top: 6px;" id="static-issue">⚠️ Default hostname 'svr04' flagged</p>
    </div>
    <div class="card">
      <h3>Live SSH Attack Scenarios</h3>
      <div class="metric good" id="scenarios-score">5 / 5</div>
      <p style="font-size: 12px; color: #8b949e; margin-top: 6px;">Predefined playbooks passed</p>
    </div>
    <div class="card">
      <h3>Top Deception Killer</h3>
      <div class="metric" style="color: var(--red);" id="top-exit">a.sh (100%)</div>
      <p style="font-size: 12px; color: #8b949e; margin-top: 6px;">Immediate session abandonment</p>
    </div>
    <div class="card">
      <h3>AI Optimization Engine</h3>
      <div class="metric" style="color: var(--accent);" id="ai-model">Groq (Llama-3.3)</div>
      <p style="font-size: 12px; color: #8b949e; margin-top: 6px;">Live Root-Cause & Patch Generator</p>
    </div>
  </div>

  <div class="charts-grid">
    <div class="card">
      <h3>Markov Chain: Command -> Disconnect (EXIT) Probabilities</h3>
      <div style="height: 260px;">
        <canvas id="markovChart"></canvas>
      </div>
    </div>
    <div class="card">
      <h3>Attacker Session Clusters</h3>
      <div style="height: 260px;">
        <canvas id="clusterChart"></canvas>
      </div>
    </div>
  </div>

  <div class="card" style="margin-top: 20px;">
    <h3>🤖 AI Optimization & Automated Deception Patch Report</h3>
    <div class="report-box" id="ai-report">Click 'Run Full Audit Pipeline' to query Groq LLM and generate real-time deception patches...</div>
  </div>

  <script>
    let markovChart = null;
    let clusterChart = null;

    function initCharts(labels, data, clusterCounts) {
      const ctxM = document.getElementById('markovChart').getContext('2d');
      if (markovChart) markovChart.destroy();
      markovChart = new Chart(ctxM, {
        type: 'bar',
        data: {
          labels: labels,
          datasets: [{
            label: 'Abandonment Probability',
            data: data,
            backgroundColor: '#f85149',
            borderRadius: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            y: { beginAtZero: true, max: 1.0, grid: { color: '#30363d' }, ticks: { color: '#8b949e' } },
            x: { grid: { display: false }, ticks: { color: '#8b949e' } }
          },
          plugins: { legend: { display: false } }
        }
      });

      const ctxC = document.getElementById('clusterChart').getContext('2d');
      if (clusterChart) clusterChart.destroy();
      clusterChart = new Chart(ctxC, {
        type: 'doughnut',
        data: {
          labels: ['Cluster 0: Recon', 'Cluster 1: Payload'],
          datasets: [{
            data: clusterCounts,
            backgroundColor: ['#58a6ff', '#d29922'],
            borderWidth: 0
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { position: 'bottom', labels: { color: '#c9d1d9' } }
          }
        }
      });
    }

    // Default initialization
    initCharts(['a.sh', 'lscpu', 'curl', 'crontab', 'uname'], [1.0, 0.57, 0.50, 0.38, 0.20], [6, 4]);

    async function executeAudit() {
      const btn = document.getElementById('run-btn');
      const loader = document.getElementById('loader');
      btn.disabled = true;
      loader.style.display = 'inline';

      try {
        const res = await fetch('/api/run');
        const data = await res.json();

        // Update Metrics
        document.getElementById('realism-score').innerText = data.static_report.realism_score_pct + '%';
        if (data.static_report.issues_found.length > 0) {
          document.getElementById('static-issue').innerText = '⚠️ ' + data.static_report.issues_found[0];
        } else {
          document.getElementById('static-issue').innerText = '✅ No static deception leaks';
        }

        document.getElementById('scenarios-score').innerText = 
          data.attack_report.scenarios_passed + ' / ' + data.attack_report.total_scenarios_run;

        // Parse Markov Triggers
        const triggers = data.ml_report.predicted_exit_probabilities;
        const labels = Object.keys(triggers).map(k => k.replace(' -> EXIT', ''));
        const values = Object.values(triggers);
        if (labels.length > 0) {
          document.getElementById('top-exit').innerText = labels[0] + ' (' + (values[0] * 100).toFixed(0) + '%)';
        }

        // Parse Clusters
        const c0Count = (data.ml_report.behavioral_clusters['Cluster_0 (Reconnaissance/Probing)'] || []).length;
        const c1Count = (data.ml_report.behavioral_clusters['Cluster_1 (Payload/Exploitation)'] || []).length;

        initCharts(labels, values, [c0Count, c1Count]);

        // Render AI Report
        document.getElementById('ai-report').innerText = data.ai_feedback;

      } catch (err) {
        document.getElementById('ai-report').innerText = 'Error running audit pipeline: ' + err;
      } finally {
        btn.disabled = false;
        loader.style.display = 'none';
      }
    }
  </script>
</body>
</html>
"""

class BeekeeperHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/" or url.path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode("utf-8"))
        elif url.path == "/api/run":
            # Run the 4 modules
            static_report = run_static_validation()
            attack_report = evaluate_attack_scenarios()
            ml_report = run_ml_analysis()
            ai_feedback = generate_feedback(static_report, attack_report, ml_report)

            response_data = {
                "static_report": static_report,
                "attack_report": attack_report,
                "ml_report": ml_report,
                "ai_feedback": ai_feedback
            }

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response_data).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

def run_server():
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), BeekeeperHandler) as httpd:
        print(f"===========================================================")
        print(f"🐝 Beekeeper Web Interface is LIVE at: http://localhost:{PORT}")
        print(f"===========================================================")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server.")

if __name__ == "__main__":
    run_server()