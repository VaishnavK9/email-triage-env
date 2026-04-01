"""
Inference script for Email Triage Environment.
"""
import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from env.email_triage_env import EmailTriageEnv

load_dotenv()

# Required env variables per hackathon rules
API_BASE_URL = os.getenv("API_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME   = os.getenv("MODEL_NAME", "gpt-4o-mini")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

CATEGORIES = ["urgent", "normal", "spam", "support", "billing", "feedback"]

SYSTEM_PROMPT = """You are an expert email triage assistant.
Classify the email into exactly one of: urgent, normal, spam, support, billing, feedback.
Reply with ONLY the category name — one word, nothing else."""

client = OpenAI(api_key=OPENAI_API_KEY, base_url=API_BASE_URL)

TEMPERATURE = 0
MAX_TOKENS  = 10
MAX_STEPS   = 50
FALLBACK_ACTION = "normal"


def parse_model_action(text: str) -> str:
    prediction = text.strip().lower()
    if prediction in CATEGORIES:
        return prediction
    # Try to find a category word inside a longer response
    for cat in CATEGORIES:
        if cat in prediction:
            return cat
    return FALLBACK_ACTION


def run_task(task_name: str, num_emails: int, seed: int = 42):
    print(f"\n{'='*50}")
    print(f"Task: {task_name} | Emails: {num_emails} | Seed: {seed}")
    print('='*50)

    env = EmailTriageEnv(max_emails=num_emails)
    obs, _ = env.reset(seed=seed)
    done = False
    step = 0
    total_reward = 0.0

    while not done and step < MAX_STEPS:
        user_prompt = f"""Classify this email:

From: {obs['sender']}
Subject: {obs['subject']}
Body: {obs['body']}

Reply with only the category name."""

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": user_prompt}
        ]

        try:
            completion = client.chat.completions.create(
                model=MODEL_NAME,
                messages=messages,
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS,
                stream=False,
            )
            response_text = completion.choices[0].message.content or ""
        except Exception as exc:
            print(f"  [Warning] Model request failed ({exc}). Using fallback.")
            response_text = FALLBACK_ACTION

        action_str = parse_model_action(response_text)
        print(f"  Step {step+1}: '{obs['subject'][:40]}...' → predicted: {action_str}")

        obs, reward, done, _, info = env.step(action_str)
        total_reward += reward
        step += 1

        if done:
            print(f"  Episode complete.")
            break

    accuracy = sum(
        1 for h in env.history if h["predicted"] == h["correct"]
    ) / len(env.history) if env.history else 0.0

    score = max(0.0, min(1.0, (total_reward + num_emails) / (2 * num_emails)))

    print(f"\n  Total reward : {total_reward:.2f}")
    print(f"  Accuracy     : {accuracy*100:.1f}%")
    print(f"  Score (0-1)  : {score:.3f}")

    return {
        "task": task_name,
        "score": round(score, 3),
        "accuracy": round(accuracy, 3),
        "total_reward": round(total_reward, 2),
        "steps": step
    }


def main():
    print("Email Triage Environment — Baseline Inference")
    print(f"Model: {MODEL_NAME}")
    print(f"API:   {API_BASE_URL}")

    results = []

    # Task 1: Easy — 10 obvious emails
    results.append(run_task("easy_triage",   num_emails=10, seed=42))

    # Task 2: Medium — 20 mixed emails
    results.append(run_task("medium_triage", num_emails=20, seed=42))

    # Task 3: Hard — 30 emails with edge cases
    results.append(run_task("hard_triage",   num_emails=30, seed=42))

    print(f"\n{'='*50}")
    print("FINAL RESULTS")
    print('='*50)
    for r in results:
        print(f"  {r['task']:20s} → score: {r['score']:.3f} | accuracy: {r['accuracy']*100:.1f}%")

    # Save results
    with open("baseline_scores.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\n  Saved to baseline_scores.json")


if __name__ == "__main__":
    main()
