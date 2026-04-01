import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

CATEGORIES = ["urgent", "normal", "spam", "support", "billing", "feedback"]

SYSTEM_PROMPT = """You are an expert email triage assistant.

Your job is to classify incoming emails into exactly one of these categories:
- urgent: Needs immediate attention (server down, security breach, critical failure)
- normal: Routine internal communication (meetings, announcements, updates)
- spam: Unsolicited, promotional, or phishing emails
- support: User needs help with a product or service issue
- billing: Payment, invoice, refund, or subscription related
- feedback: User opinions, suggestions, complaints about product/UX

Rules:
1. Reply with ONLY the category name — nothing else.
2. No punctuation, no explanation, just the single word.
3. Be careful with tricky emails that contain misleading keywords.
4. If an email says "urgent" but is just a routine reminder, classify as normal.
5. Phishing emails pretending to be support should be classified as spam.

Valid responses: urgent, normal, spam, support, billing, feedback"""


class LLMAgent:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("API_BASE_URL", "https://api.openai.com/v1")
        )
        self.model = os.getenv("MODEL_NAME", "gpt-4o-mini")

    def act(self, obs: dict) -> str:
        subject = obs.get("subject", "")
        body = obs.get("body", "")
        sender = obs.get("sender", "")

        user_prompt = f"""Classify this email:

From: {sender}
Subject: {subject}
Body: {body}

Reply with only the category name."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=10,
                temperature=0
            )
            prediction = response.choices[0].message.content.strip().lower()

            # Validate — if model returns something unexpected, default to normal
            if prediction not in CATEGORIES:
                print(f"  [Warning] Model returned '{prediction}', defaulting to 'normal'")
                return "normal"

            return prediction

        except Exception as e:
            print(f"  [Error] LLM call failed: {e}, using fallback")
            return self._rule_based_fallback(subject, body)

    def _rule_based_fallback(self, subject: str, body: str) -> str:
        """Keyword fallback if LLM fails."""
        text = (subject + " " + body).lower()
        if any(k in text for k in ["urgent", "down", "critical", "breach", "crash"]):
            return "urgent"
        if any(k in text for k in ["won", "prize", "click here", "claim", "inheritance"]):
            return "spam"
        if any(k in text for k in ["invoice", "charge", "refund", "payment", "billing"]):
            return "billing"
        if any(k in text for k in ["can't", "error", "help", "issue", "not working"]):
            return "support"
        if any(k in text for k in ["love", "feedback", "suggestion", "ux", "feature"]):
            return "feedback"
        return "normal"