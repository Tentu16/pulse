from openai import OpenAI
import json, os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

PROMPT = """
You are a topic normalization agent.

Given a new issue and existing canonical topics:
- Merge if they mean the same thing
- Prefer merging unless clearly different
- Canonical topic should be short and product-facing

Return JSON:
{"action":"merge|new","topic":"canonical topic"}
"""

class TopicRegistry:
    def __init__(self):
        self.topics = {}

    def normalize(self, phrase):
        if not self.topics:
            self.topics[phrase] = [phrase]
            return phrase

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": PROMPT},
                {"role": "user", "content": json.dumps({
                    "phrase": phrase,
                    "existing_topics": list(self.topics.keys())
                })}
            ],
            temperature=0
        )

        result = json.loads(response.choices[0].message.content)

        if result["action"] == "merge":
            self.topics[result["topic"]].append(phrase)
            return result["topic"]

        self.topics[result["topic"]] = [phrase]
        return result["topic"]
