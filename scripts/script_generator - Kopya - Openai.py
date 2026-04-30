import os
from openai import OpenAI
from utils.logger import log, error

# OPENAI_API_KEY ortam değişkeninden otomatik okunur
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def create_script(topic='5 interesting facts about space'):
    prompt = (
        f"Write a short, engaging 60-90 second script in English about: {topic}. "
        f"Keep sentences short and friendly, include a 1-sentence hook and a 1-sentence call-to-action at the end."
    )
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=400,
            temperature=0.8,
        )
        script = resp.choices[0].message.content.strip()
        log("Script generated")
        return script
    except Exception as e:
        error(f"Script generation failed: {e}")
        raise
