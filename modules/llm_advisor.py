import os
import json
from groq import Groq

def get_best_available_groq_model(client):
    """Auto-detects active text generation models on the Groq account."""
    preferred_order = [
        "openai/gpt-oss-120b",
        "openai/gpt-oss-20b",
        "qwen/qwen3.8-27b",
        "llama-3.3-70b-versatile",
        "llama-3.1-8b-instant"
    ]
    try:
        available_models = [m.id for m in client.models.list().data]
        for pref in preferred_order:
            if pref in available_models:
                return pref
        # Fallback to the first available non-whisper model
        text_models = [m for m in available_models if "whisper" not in m]
        if text_models:
            return text_models[0]
    except Exception:
        pass
    return "openai/gpt-oss-20b"

def generate_feedback(static_report, attack_report, ml_report):
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        return (
            "ERROR: GROQ_API_KEY environment variable is missing.\n"
            "Set it in PowerShell: $env:GROQ_API_KEY=\"gsk_...\""
        )

    client = Groq(api_key=api_key)
    target_model = get_best_available_groq_model(client)

    prompt = f"""
    You are Beekeeper, an automated AI Honeypot Optimization Engine analyzing a LIVE Cowrie SSH Honeypot.
    Review the live evaluation telemetry below:

    [1. LIVE STATIC SSH AUDIT]
    {json.dumps(static_report, indent=2)}

    [2. LIVE SSH ATTACK SCENARIO FAILURES]
    {json.dumps(attack_report, indent=2)}

    [3. REAL COWRIE.JSON ML CLUSTERS & MARKOV EXIT TRIGGERS]
    {json.dumps(ml_report, indent=2)}

    Generate a structured technical optimization report:
    1. **Root-Cause Deception Analysis**: Analyze why attackers in Cluster 0 and Cluster 1 disconnect after specific commands (e.g., a.sh at 100% and lscpu at 54%).
    2. **Exact Cowrie `txtcmds` Files**: Provide realistic Linux terminal output to save inside `targets/cowrie-txtcmds/usr/bin/lscpu` and `targets/cowrie-txtcmds/usr/bin/crontab` so Cowrie responds without throwing 'command not found'.
    3. **Filesystem & Hostname Hardening**: Concrete instructions to replace the default 'svr04' hostname and modify Cowrie's honeyfs `/proc/cpuinfo`.
    """

    try:
        print(f"      [LLM Advisor] Querying Groq (Model: {target_model})...")
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are Beekeeper, an expert cybersecurity AI advisor for deceptive honeypot architecture and Cowrie optimization."
                },
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model=target_model,
            temperature=0.2,
            max_tokens=4096,
        )
        return chat_completion.choices[0].message.content

    except Exception as e:
        return f"ERROR: Groq generation failed: {str(e)}"