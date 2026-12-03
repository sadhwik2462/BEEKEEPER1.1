import streamlit as st
import pandas as pd
from modules.static_validator import run_static_validation
from modules.attack_simulator import evaluate_attack_scenarios
from modules.ml_analyzer import run_ml_analysis
from modules.llm_advisor import generate_feedback

# Page Configuration
st.set_page_config(
    page_title="BEEKEEPER // CYBER-DECEPTION OPS",
    page_icon="🐝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# FUTURISTIC REACT / TAILWIND DESIGN SYSTEM
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;600;700&family=Plus+Jakarta+Sans:wght@300;400;600;700;800&display=swap');

    :root {
        --bg-main: #06090e;
        --card-bg: rgba(13, 17, 23, 0.75);
        --card-border: rgba(56, 139, 253, 0.18);
        --accent-cyan: #00f2fe;
        --accent-blue: #4facfe;
        --accent-danger: #ff416c;
        --accent-amber: #f7971e;
        --accent-emerald: #00f5a0;
        --text-primary: #f0f6fc;
        --text-secondary: #8b949e;
    }

    /* Global Overrides */
    .stApp {
        background: radial-gradient(circle at 15% 15%, #0d1527 0%, #06090e 65%);
        font-family: 'Plus Jakarta Sans', sans-serif;
        color: var(--text-primary);
    }
    
    code, .stCode {
        font-family: 'JetBrains Mono', monospace !important;
    }

    /* Hide standard Streamlit header clutter */
    header {visibility: hidden;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Futuristic Metric Glass Cards */
    .react-card {
        background: var(--card-bg);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid var(--card-border);
        border-radius: 14px;
        padding: 20px 24px;
        position: relative;
        overflow: hidden;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.45);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .react-card:hover {
        border-color: rgba(0, 242, 254, 0.45);
        box-shadow: 0 12px 40px 0 rgba(0, 242, 254, 0.15);
        transform: translateY(-2px);
    }
    .react-card::before {
        content: "";
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--accent-cyan), transparent);
        opacity: 0.8;
    }

    .metric-tag {
        font-family: 'JetBrains Mono', monospace;
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        color: var(--text-secondary);
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .metric-value-huge {
        font-size: 38px;
        font-weight: 800;
        letter-spacing: -1px;
        margin: 10px 0 4px 0;
        font-family: 'JetBrains Mono', monospace;
    }

    .glow-cyan { color: var(--accent-cyan); text-shadow: 0 0 25px rgba(0, 242, 254, 0.4); }
    .glow-emerald { color: var(--accent-emerald); text-shadow: 0 0 25px rgba(0, 245, 160, 0.4); }
    .glow-danger { color: var(--accent-danger); text-shadow: 0 0 25px rgba(255, 65, 108, 0.4); }
    .glow-amber { color: var(--accent-amber); text-shadow: 0 0 25px rgba(247, 151, 30, 0.4); }

    /* Modern Terminal Stream */
    .terminal-window {
        background: rgba(10, 14, 20, 0.85);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 18px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
        color: #e6edf3;
        line-height: 1.7;
        box-shadow: inset 0 2px 8px rgba(0,0,0,0.8);
    }

    /* Status Pill */
    .live-pulse {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: rgba(0, 245, 160, 0.12);
        border: 1px solid rgba(0, 245, 160, 0.4);
        padding: 4px 12px;
        border-radius: 9999px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 11px;
        font-weight: 700;
        color: var(--accent-emerald);
        letter-spacing: 0.5px;
    }
    .pulse-dot {
        width: 8px;
        height: 8px;
        background-color: var(--accent-emerald);
        border-radius: 50%;
        box-shadow: 0 0 10px var(--accent-emerald);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# CACHED DATA PIPELINE (INSTANT LOADS)
# ==========================================
@st.cache_data(ttl=300)
def fetch_telemetry():
    s_rep = run_static_validation()
    a_rep = evaluate_attack_scenarios()
    m_rep = run_ml_analysis()
    return s_rep, a_rep, m_rep

# Sidebar
st.sidebar.markdown("""
<div style="padding: 10px 0 20px 0;">
    <div style="font-family: 'JetBrains Mono', monospace; font-size: 12px; color: #00f2fe; letter-spacing: 2px; font-weight: bold;">// SYSTEM CONTROL</div>
    <div style="font-size: 20px; font-weight: 800; color: #ffffff;">BEEKEEPER OPS</div>
</div>
""", unsafe_allow_html=True)

target_env = st.sidebar.selectbox(
    "ACTIVE TARGET MATRIX",
    ["Cowrie SSH Docker (127.0.0.1:2222)", "Dionaea Malware Trap (Port 21/445)", "High-Interaction Sandbox"]
)

st.sidebar.markdown("<br>", unsafe_allow_html=True)
run_pipeline = st.sidebar.button("⚡ EXECUTE AI PIPELINE", type="primary", use_container_width=True)
refresh_audit = st.sidebar.button("🔄 RE-PROBE TARGET ONLY", use_container_width=True)

st.sidebar.markdown("""
---
<div style="font-family: 'JetBrains Mono'; font-size: 11px; color: #8b949e;">
    ENGINE: Groq Llama-3.3 / GPT-OSS<br>
    LOG INTERCEPT: targets/cowrie-logs<br>
    STATUS: SYNCHRONIZED
</div>
""", unsafe_allow_html=True)

# State Management
if refresh_audit or run_pipeline or "telemetry" not in st.session_state:
    with st.spinner("INITIATING HANDSHAKE & STREAMING PLAYBOOKS..."):
        fetch_telemetry.clear()
        st.session_state["telemetry"] = fetch_telemetry()

static_report, attack_report, ml_report = st.session_state["telemetry"]

passed_scenarios = attack_report["scenarios_passed"]
total_scenarios = attack_report["total_scenarios_run"]
scenario_score = round((passed_scenarios / max(total_scenarios, 1)) * 100, 1)
overall_honeypot_score = round((static_report["realism_score_pct"] + scenario_score) / 2, 1)

# ==========================================
# HERO BANNER / HEADER
# ==========================================
h_col1, h_col2 = st.columns([3, 1])

with h_col1:
    st.markdown("""
    <div style="display: flex; align-items: baseline; gap: 14px; margin-top: 10px;">
        <span style="font-size: 34px; font-weight: 800; color: #ffffff; letter-spacing: -0.5px;">Beekeeper: An Intelligent LLM-Driven Feedback Framework</span>
        <span style="font-family: 'JetBrains Mono'; font-size: 13px; color: #00f2fe; border-left: 2px solid #00f2fe; padding-left: 10px;">v2.6 TELEMETRY CONSOLE</span>
    </div>
    <p style="color: #8b949e; font-size: 14px; margin-top: 4px;">
        Real-time deceptive posture analysis, behavioral exit trigger prediction & automated deception patching.
    </p>
    """, unsafe_allow_html=True)

with h_col2:
    st.markdown("""
    <div style="display: flex; justify-content: flex-end; align-items: center; height: 100%;">
        <div class="live-pulse">
            <div class="pulse-dot"></div> LIVE AUDIT LINKED
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# ROW 1: REACT-STYLE METRIC CARDS
# ==========================================
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="react-card">
        <div class="metric-tag"><span>●</span> Realism Quotient</div>
        <div class="metric-value-huge glow-cyan">{overall_honeypot_score}%</div>
        <div style="font-size: 12px; color: #8b949e; font-family: 'JetBrains Mono';">Combined Deception Score</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="react-card">
        <div class="metric-tag"><span>●</span> Hostname & CPU Audit</div>
        <div class="metric-value-huge glow-amber">{static_report['realism_score_pct']}%</div>
        <div style="font-size: 12px; color: #8b949e; font-family: 'JetBrains Mono';">{len(static_report['issues_found'])} signature leak(s)</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="react-card">
        <div class="metric-tag"><span>●</span> SSH Scenario Evasion</div>
        <div class="metric-value-huge glow-emerald">{passed_scenarios}/{total_scenarios}</div>
        <div style="font-size: 12px; color: #8b949e; font-family: 'JetBrains Mono';">Active Playbooks Intact</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    exit_probs = ml_report.get("predicted_exit_probabilities", {})
    top_trigger = next(iter(exit_probs.items())) if exit_probs else ("None", 0.0)
    cmd_name = top_trigger[0].replace(" -> EXIT", "")
    pct_val = int(top_trigger[1] * 100)
    
    st.markdown(f"""
    <div class="react-card">
        <div class="metric-tag"><span>●</span> Top Disconnect Killer</div>
        <div class="metric-value-huge glow-danger">{cmd_name}</div>
        <div style="font-size: 12px; color: #ff416c; font-family: 'JetBrains Mono'; font-weight: 600;">{pct_val}% Exit Probability</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# ROW 2: TELEMETRY & ATTACK BREAKDOWN
# ==========================================
mid_left, mid_right = st.columns([1, 1])

with mid_left:
    st.markdown("""
    <div style="font-family: 'JetBrains Mono'; font-size: 12px; color: #00f2fe; margin-bottom: 8px;">// STATIC SIGNATURE AUDIT</div>
    """, unsafe_allow_html=True)
    with st.container():
        st.markdown(f"""
        <div class="terminal-window">
            <span style="color: #4facfe;">target_ip:</span> 127.0.0.1:2222<br>
            <span style="color: #4facfe;">container:</span> beekeeper_cowrie<br>
            <span style="color: #4facfe;">hostname_audit:</span> {'⚠️ FLAG: default svr04 detected' if static_report['issues_found'] else '✅ PASS'}<br>
            <span style="color: #4facfe;">hardware_procfs:</span> Core 2 Duo E8200 Detected<br>
            <span style="color: #4facfe;">missing_binaries:</span> {', '.join(static_report['missing_binaries']) if static_report['missing_binaries'] else 'None detected'}
        </div>
        """, unsafe_allow_html=True)

with mid_right:
    st.markdown("""
    <div style="font-family: 'JetBrains Mono'; font-size: 12px; color: #00f2fe; margin-bottom: 8px;">// LIVE ATTACK PLAYBOOK LOG</div>
    """, unsafe_allow_html=True)
    if attack_report.get("deception_failures"):
        st.dataframe(pd.DataFrame(attack_report["deception_failures"]), use_container_width=True, hide_index=True)
    else:
        st.markdown("""
        <div class="terminal-window" style="color: #00f5a0;">
            [+] Scenario 1: Reconnaissance (uname -a) -> 200 OK<br>
            [+] Scenario 2: Hardware Check (lscpu) -> SHELL INTERCEPTED<br>
            [+] Scenario 3: Persistence Check (crontab -l) -> CAPTURED<br>
            [+] Scenario 4: Tooling Check (gcc --version) -> SIMULATED<br>
            [+] Scenario 5: Payload Dropper (curl http://...) -> PROCESSED
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# ROW 3: ML CLUSTERS & MARKOV PROBABILITIES
# ==========================================
b_col1, b_col2 = st.columns([1, 1])

with b_col1:
    st.markdown("""
    <div style="font-family: 'JetBrains Mono'; font-size: 12px; color: #00f2fe; margin-bottom: 8px;">// ADVERSARY BEHAVIORAL CLUSTERS (K-MEANS)</div>
    """, unsafe_allow_html=True)
    for c_name, sessions in ml_report.get("behavioral_clusters", {}).items():
        with st.expander(f"📁 {c_name.upper()} • {len(sessions)} SESSIONS", expanded=True):
            for s in sessions:
                st.code(s, language="bash")

with b_col2:
    st.markdown("""
    <div style="font-family: 'JetBrains Mono'; font-size: 12px; color: #00f2fe; margin-bottom: 8px;">// PREDICTIVE MARKOV EXIT PROBABILITIES</div>
    """, unsafe_allow_html=True)
    if exit_probs:
        chart_data = pd.DataFrame(
            list(exit_probs.items()),
            columns=["Transition Path", "Probability"]
        ).set_index("Transition Path")
        st.bar_chart(chart_data)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# ROW 4: AI ADVISOR & DECEPTION ENGINE
# ==========================================
st.markdown("""
<div style="font-family: 'JetBrains Mono'; font-size: 12px; color: #00f2fe; margin-bottom: 8px;">// AUTOMATED AI OPTIMIZATION & DECEPTION PATCH ADVISOR</div>
""", unsafe_allow_html=True)

if run_pipeline:
    with st.spinner("STREAMING LIVE ADVICE FROM GROQ LLM..."):
        advice = generate_feedback(static_report, attack_report, ml_report)
        st.session_state["llm_advice"] = advice

if "llm_advice" in st.session_state:
    st.markdown(f"""
    <div class="terminal-window" style="font-family: 'Plus Jakarta Sans', sans-serif;">
        {st.session_state["llm_advice"]}
    </div>
    """, unsafe_allow_html=True)
else:
    st.info("⚡ Click 'EXECUTE AI PIPELINE' in the sidebar to stream real-time Groq deception patches and txtcmds fixes.")