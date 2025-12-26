from openai import OpenAI
import json

client = OpenAI()

SYSTEM_PROMPT = """
You are an AI agent extracting product feedback.

Extract ALL user complaints, feature requests, and feedback.
Be high recall. Multiple issues per review allowed.

Return JSON:
{
  "issues": [],
  "requests": [],
  "feedback": []
}
"""

def extract_topics(text):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text}
        ],
        temperature=0
    )
    return json.loads(resp.choices[0].message.content)
