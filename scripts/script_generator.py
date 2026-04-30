import os, re
from openai import OpenAI
from utils.logger import log, error

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
    default_headers={
        "HTTP-Referer": os.getenv("OPENROUTER_SITE_URL", "http://localhost"),
        "X-Title": os.getenv("OPENROUTER_APP_NAME", "YoutubeAutomationLocal"),
    },
)

def _fallback(topic:str):
    txt = (f"You won't believe these facts about {topic}! "
           f"First, ... Second, ... Third, ... Fourth, ... Finally, ... "
           f"Thanks for watching! Like and subscribe for more {topic} videos.")
    return {
        "title": f"{topic} — 5 Quick Facts",
        "description": f"Fast facts about {topic}. #shorts #{topic.split()[0].lower()}",
        "script": txt
    }

def _sentences(text:str):
    # Basit ve sağlam bir cümleleyici
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    return [p.strip() for p in parts if p.strip()]

def create_script(topic='Space facts'):
    prompt = (
        "You are writing a short YouTube Shorts script.\n"
        f"Topic: {topic}\n"
        "- 60–90s, punchy and simple.\n"
        "- Start with a 1-sentence hook.\n"
        "- 5 quick facts (one sentence each).\n"
        "- End with a 1-sentence CTA.\n"
        "Return JSON with keys: title, description, script.\n"
        "Description should include 3-5 relevant hashtags.\n"
    )
    model = os.getenv("OPENAI_MODEL", "meta-llama/llama-3.1-8b-instruct")
    try:
        resp = client.chat.completions.create(
            model=model,
            messages=[{"role":"user","content":prompt}],
            max_tokens=500, temperature=0.8
        )
        content = resp.choices[0].message.content
        # İçerik JSON olmayabilir; basit çıkarım:
        title_match = re.search(r'"title"\s*:\s*"([^"]+)"', content)
        desc_match  = re.search(r'"description"\s*:\s*"([^"]+)"', content)
        script_match= re.search(r'"script"\s*:\s*"([\s\S]+?)"', content)

        title = title_match.group(1) if title_match else f"{topic} — Quick Facts"
        description = desc_match.group(1) if desc_match else f"Quick facts about {topic} #shorts"
        script = script_match.group(1) if script_match else content

        # kaç sahne? (cümle bazlı)
        sentences = _sentences(script)
        log(f"Script generated via {model} ({len(sentences)} sentences)")
        return {"title":title, "description":description, "sentences":sentences}
    except Exception as e:
        error(f"LLM error, fallback used: {e}")
        fb = _fallback(topic)
        return {"title":fb["title"], "description":fb["description"], "sentences":_sentences(fb["script"])}

