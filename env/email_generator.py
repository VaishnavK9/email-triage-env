import random

EMAIL_DATA = {
    "urgent": [
        {
            "subject": "URGENT: Production database is down",
            "body": "Our main database has crashed. All users are affected. Need immediate help.",
            "sender": "devops@company.com"
        },
        {
            "subject": "Critical security breach detected",
            "body": "Unauthorized access detected on our servers. Immediate action required to contain the breach.",
            "sender": "security@company.com"
        },
        {
            "subject": "Payment gateway failure - losing revenue",
            "body": "Customers cannot complete purchases. Payment gateway has been down for 30 minutes.",
            "sender": "cto@startup.com"
        },
        {
            "subject": "Server CPU at 100% - site unresponsive",
            "body": "All services are timing out. CPU usage has been at 100% for the last 15 minutes.",
            "sender": "alerts@monitoring.io"
        },
        {
            "subject": "Data loss risk - backup failed",
            "body": "Automated backup failed last night. We are at risk of data loss. Please escalate immediately.",
            "sender": "sysadmin@firm.com"
        },
    ],

    "spam": [
        {
            "subject": "Congratulations! You've won an iPhone 16!",
            "body": "Click the link below to claim your free iPhone. Limited time offer!",
            "sender": "promo@freegiifts.xyz"
        },
        {
            "subject": "Make $5000/day working from home",
            "body": "No experience needed. Join thousands already making money online. Sign up now!",
            "sender": "jobs@quickcash99.net"
        },
        {
            "subject": "Your account has been compromised - verify now",
            "body": "Click here immediately to secure your account and avoid suspension.",
            "sender": "security@paypa1.fake.com"
        },
        {
            "subject": "Exclusive offer just for you!",
            "body": "Buy 1 get 10 free! Only 3 spots left. Act now before it's too late!!!",
            "sender": "deals@spammy-shop.biz"
        },
        {
            "subject": "You have an unclaimed inheritance",
            "body": "A distant relative has left you $2.5 million. Contact our lawyer to claim it.",
            "sender": "barrister.johnson@gmail.com"
        },
    ],

    "support": [
        {
            "subject": "Cannot reset my password",
            "body": "I've tried resetting my password 3 times but never receive the email. Please help.",
            "sender": "user452@gmail.com"
        },
        {
            "subject": "App keeps crashing on my phone",
            "body": "Every time I open the app it crashes after 2 seconds. I'm on Android 13.",
            "sender": "mobiluser@hotmail.com"
        },
        {
            "subject": "My account was banned by mistake",
            "body": "I received a ban notice but I haven't violated any rules. Please review my account.",
            "sender": "innocent.user@yahoo.com"
        },
        {
            "subject": "How do I export my data?",
            "body": "I want to download all my data before cancelling my subscription. Where can I do this?",
            "sender": "leaving.user@gmail.com"
        },
        {
            "subject": "Feature not working as described",
            "body": "The bulk upload feature mentioned in your docs doesn't seem to work. Getting a 500 error.",
            "sender": "developer.raj@techfirm.in"
        },
    ],

    "billing": [
        {
            "subject": "Charged twice for the same order",
            "body": "I see two identical charges on my credit card for order #45821. Please refund one.",
            "sender": "angry.customer@gmail.com"
        },
        {
            "subject": "Request for GST invoice",
            "body": "We need a proper GST invoice for our records. Our GSTIN is 27ABCDE1234F1Z5.",
            "sender": "accounts@indiacorp.in"
        },
        {
            "subject": "Cancel my subscription immediately",
            "body": "Please cancel my Pro subscription and refund the unused portion of this month.",
            "sender": "priya.sharma@gmail.com"
        },
        {
            "subject": "Wrong plan activated on my account",
            "body": "I signed up for the Basic plan but was charged for Enterprise. Please fix this.",
            "sender": "rohit.k@startup.io"
        },
        {
            "subject": "Payment failed but money deducted",
            "body": "My payment failed at checkout but Rs. 2999 was deducted from my account. Order ID: 78234.",
            "sender": "confused.buyer@outlook.com"
        },
    ],

    "feedback": [
        {
            "subject": "Amazing product, one small suggestion",
            "body": "Love the app! Would be great if you could add a dark mode. Keep up the great work!",
            "sender": "happy.user@gmail.com"
        },
        {
            "subject": "Your customer support is outstanding",
            "body": "Just wanted to say your team helped me resolve my issue in under 5 minutes. Incredible!",
            "sender": "satisfied@customer.com"
        },
        {
            "subject": "Feature request: Bulk export",
            "body": "It would save us hours every week if we could export reports in bulk as CSV. Please consider!",
            "sender": "power.user@enterprise.com"
        },
        {
            "subject": "Terrible UX on the mobile app",
            "body": "The new update made the app really hard to use. Buttons are too small and navigation is confusing.",
            "sender": "frustrated@user.net"
        },
        {
            "subject": "Suggestion: Add keyboard shortcuts",
            "body": "As a power user I'd love keyboard shortcuts for common actions. Would boost productivity a lot.",
            "sender": "developer.anu@gmail.com"
        },
    ],

    "normal": [
        {
            "subject": "Team standup moved to 10:30 AM",
            "body": "Just a heads up — tomorrow's standup is shifted from 10 AM to 10:30 AM. Same link.",
            "sender": "manager@company.com"
        },
        {
            "subject": "Q2 report is ready for review",
            "body": "I've uploaded the Q2 performance report to the shared drive. Please review by Friday.",
            "sender": "analyst@company.com"
        },
        {
            "subject": "Office closed on April 14th",
            "body": "Reminder that the office will be closed on April 14th for Dr. Ambedkar Jayanti.",
            "sender": "hr@company.com"
        },
        {
            "subject": "New joinee introduction - Arjun Mehta",
            "body": "Please welcome Arjun Mehta who is joining our backend team starting Monday!",
            "sender": "hr@company.com"
        },
        {
            "subject": "Lunch order for Friday?",
            "body": "Hey, are we doing a team lunch this Friday? Let me know so I can make a reservation.",
            "sender": "teammate@company.com"
        },
    ],
}

# Edge cases — tricky emails that look like one category but are another
EDGE_CASES = [
    {
        "label": "normal",
        "subject": "Urgent reminder: Submit timesheets",
        "body": "Please submit your timesheets by EOD. This is a routine reminder.",
        "sender": "hr@company.com"
    },
    {
        "label": "support",
        "subject": "Love the app but it won't open",
        "body": "I really enjoy using your service but since yesterday the app won't open at all.",
        "sender": "user@gmail.com"
    },
    {
        "label": "billing",
        "subject": "Urgent: My refund hasn't arrived",
        "body": "It's been 10 days since you said my refund would process. Still nothing in my account.",
        "sender": "waiting@customer.com"
    },
    {
        "label": "spam",
        "subject": "Support ticket #9821 - Account issue",
        "body": "Your account needs verification. Click here to avoid losing access.",
        "sender": "support@fake-company.phish.net"
    },
]


def generate_email():
    """Returns a random email with its correct label."""
    # 80% normal emails, 20% edge cases
    if random.random() < 0.2:
        return random.choice(EDGE_CASES)
    
    label = random.choice(list(EMAIL_DATA.keys()))
    email = random.choice(EMAIL_DATA[label]).copy()
    email["label"] = label
    return email


def generate_batch(size=50):
    """Generate a batch of emails for one episode."""
    return [generate_email() for _ in range(size)]


def get_dataset_stats():
    """Print dataset statistics."""
    total = sum(len(v) for v in EMAIL_DATA.values()) + len(EDGE_CASES)
    print(f"Total templates: {total}")
    for label, emails in EMAIL_DATA.items():
        print(f"  {label}: {len(emails)} templates")
    print(f"  edge cases: {len(EDGE_CASES)}")