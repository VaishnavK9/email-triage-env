"""
Three graders for Email Triage Environment.
Each returns a score between 0.0 and 1.0.
"""
from env.email_triage_env import EmailTriageEnv

EASY_EMAILS = [
    {"subject": "URGENT: Production database is down",
     "body": "Our main database has crashed. All users affected.",
     "sender": "devops@company.com", "label": "urgent"},
    {"subject": "Congratulations! You've won an iPhone 16!",
     "body": "Click the link below to claim your free iPhone.",
     "sender": "promo@freegiifts.xyz", "label": "spam"},
    {"subject": "Cannot reset my password",
     "body": "I've tried resetting my password 3 times but never receive the email.",
     "sender": "user452@gmail.com", "label": "support"},
    {"subject": "Charged twice for the same order",
     "body": "I see two identical charges on my credit card. Please refund one.",
     "sender": "angry.customer@gmail.com", "label": "billing"},
    {"subject": "Love your product!",
     "body": "Just wanted to say your app has made my workflow so much better.",
     "sender": "happyuser@gmail.com", "label": "feedback"},
    {"subject": "Team standup moved to 10:30 AM",
     "body": "Just a heads up — tomorrow's standup is shifted to 10:30 AM.",
     "sender": "manager@company.com", "label": "normal"},
    {"subject": "Make $5000/day working from home",
     "body": "No experience needed. Join thousands making money online!",
     "sender": "jobs@quickcash99.net", "label": "spam"},
    {"subject": "Critical security breach detected",
     "body": "Unauthorized access on our servers. Immediate action required.",
     "sender": "security@company.com", "label": "urgent"},
    {"subject": "App keeps crashing on my phone",
     "body": "Every time I open the app it crashes after 2 seconds.",
     "sender": "mobileuser@hotmail.com", "label": "support"},
    {"subject": "Request for GST invoice",
     "body": "We need a proper GST invoice. Our GSTIN is 27ABCDE1234F1Z5.",
     "sender": "accounts@indiacorp.in", "label": "billing"},
]

MEDIUM_EMAILS = EASY_EMAILS + [
    {"subject": "Urgent reminder: Submit timesheets",
     "body": "Please submit your timesheets by EOD. Routine reminder.",
     "sender": "hr@company.com", "label": "normal"},
    {"subject": "Support ticket #9821 - Account issue",
     "body": "Your account needs verification. Click here to avoid losing access.",
     "sender": "support@fake-company.phish.net", "label": "spam"},
    {"subject": "Love the app but it won't open",
     "body": "I really enjoy your service but since yesterday the app won't open.",
     "sender": "user@gmail.com", "label": "support"},
    {"subject": "Urgent: My refund hasn't arrived",
     "body": "It's been 10 days since you said my refund would process.",
     "sender": "waiting@customer.com", "label": "billing"},
    {"subject": "Payment gateway failure - losing revenue",
     "body": "Customers cannot complete purchases. Gateway down 30 minutes.",
     "sender": "cto@startup.com", "label": "urgent"},
    {"subject": "Terrible UX on the mobile app",
     "body": "The new update made the app really hard to use.",
     "sender": "frustrated@user.net", "label": "feedback"},
    {"subject": "New joinee introduction - Arjun Mehta",
     "body": "Please welcome Arjun Mehta joining our backend team Monday!",
     "sender": "hr@company.com", "label": "normal"},
    {"subject": "Wrong plan activated on my account",
     "body": "I signed up for Basic but was charged for Enterprise.",
     "sender": "rohit.k@startup.io", "label": "billing"},
    {"subject": "Feature request: Bulk export",
     "body": "It would save us hours if we could export reports in bulk as CSV.",
     "sender": "power.user@enterprise.com", "label": "feedback"},
    {"subject": "Your account has been compromised - verify now",
     "body": "Click here immediately to secure your account.",
     "sender": "security@paypa1.fake.com", "label": "spam"},
]

HARD_EMAILS = MEDIUM_EMAILS + [
    {"subject": "Urgent: Server maintenance tonight",
     "body": "Scheduled maintenance from 2-4 AM. No action needed.",
     "sender": "ops@company.com", "label": "normal"},
    {"subject": "I need help with my invoice",
     "body": "I love your product but I can't find my invoice in the dashboard.",
     "sender": "user@gmail.com", "label": "billing"},
    {"subject": "Your free trial is ending",
     "body": "Your 14-day trial ends tomorrow. Upgrade to keep access.",
     "sender": "noreply@legitapp.com", "label": "normal"},
    {"subject": "Data loss risk - backup failed",
     "body": "Automated backup failed. We are at risk. Please escalate.",
     "sender": "sysadmin@firm.com", "label": "urgent"},
    {"subject": "Re: Meeting tomorrow",
     "body": "Can't make it to the meeting. Please share notes afterwards.",
     "sender": "colleague@company.com", "label": "normal"},
    {"subject": "Your order has been cancelled",
     "body": "We cancelled your order due to payment failure. Please retry.",
     "sender": "orders@shop.com", "label": "billing"},
    {"subject": "We value your feedback!",
     "body": "Please take 2 minutes to rate your recent support experience.",
     "sender": "noreply@surveys.com", "label": "feedback"},
    {"subject": "CRITICAL: Memory usage at 98%",
     "body": "System memory at 98%. Services may crash within minutes.",
     "sender": "monitoring@alerts.io", "label": "urgent"},
    {"subject": "Can't login — is the site down?",
     "body": "Getting 503 error since this morning. Is there an outage?",
     "sender": "priya.sharma@gmail.com", "label": "support"},
    {"subject": "Please cancel and refund — worst experience",
     "body": "This is unacceptable service. Cancel my account and refund NOW.",
     "sender": "angry@user.com", "label": "billing"},
]


def _run_grader(agent_fn, email_list: list, task_name: str) -> float:
    """Core grader logic — runs agent against fixed email list."""
    correct = 0
    total = len(email_list)

    print(f"\n  [{task_name}] Running {total} emails...")

    for email in email_list:
        obs = {
            "subject": email["subject"],
            "body": email["body"],
            "sender": email["sender"],
            "step": 0,
            "total_steps": total
        }
        prediction = agent_fn(obs)
        if prediction == email["label"]:
            correct += 1

    score = round(correct / total, 3)
    print(f"  [{task_name}] Correct: {correct}/{total} → Score: {score:.3f}")
    return score


def grade_easy(agent_fn) -> float:
    """
    Easy grader — 10 obvious emails.
    Frontier models should score 0.9+
    """
    return _run_grader(agent_fn, EASY_EMAILS, "easy_triage")


def grade_medium(agent_fn) -> float:
    """
    Medium grader — 20 emails including edge cases.
    Good models score 0.8–0.95
    """
    return _run_grader(agent_fn, MEDIUM_EMAILS, "medium_triage")


def grade_hard(agent_fn) -> float:
    """
    Hard grader — 30 emails with tricky misleading subjects.
    Hard for models to score above 0.8
    """
    return _run_grader(agent_fn, HARD_EMAILS, "hard_triage")


def run_all_graders(agent_fn) -> dict:
    """Run all 3 graders and return results dict."""
    print("\n" + "="*50)
    print("RUNNING ALL GRADERS")
    print("="*50)

    results = {
        "easy_triage":   grade_easy(agent_fn),
        "medium_triage": grade_medium(agent_fn),
        "hard_triage":   grade_hard(agent_fn),
    }

    avg = sum(results.values()) / len(results)
    results["average"] = round(avg, 3)

    print(f"\n  Average score: {avg:.3f}")
    print("="*50)
    return results