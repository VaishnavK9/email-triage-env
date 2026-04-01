import gymnasium as gym
from gymnasium import spaces
from env.models import Observation, Action, Reward
from env.email_generator import generate_email, generate_batch

CATEGORIES = ["urgent", "normal", "spam", "support", "billing", "feedback"]

class EmailTriageEnv(gym.Env):
    metadata = {"render_modes": []}

    def __init__(self, max_emails=20):
        super().__init__()
        self.max_emails = max_emails
        self.current_step = 0
        self.emails = []
        self.score = 0.0
        self.history = []

        self.action_space = spaces.Discrete(len(CATEGORIES))
        self.observation_space = spaces.Dict({
            "subject":     spaces.Text(max_length=300),
            "body":        spaces.Text(max_length=1000),
            "sender":      spaces.Text(max_length=100),
            "step":        spaces.Discrete(1000),
            "total_steps": spaces.Discrete(1000),
        })

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.current_step = 0
        self.emails = generate_batch(self.max_emails)
        self.score = 0.0
        self.history = []
        obs = self._get_obs()
        return obs.model_dump(), {}

    def step(self, action):
        if isinstance(action, dict):
            category = action.get("category", "normal")
        elif isinstance(action, int):
            category = CATEGORIES[action]
        else:
            category = str(action)

        email = self.emails[self.current_step]
        correct = email["label"]

        # Reward logic with partial credit
        if category == correct:
            reward_value = 1.0
            reason = "Correct classification"
        elif correct == "urgent" and category == "normal":
            reward_value = -2.0
            reason = "Missed urgent email — high penalty"
        elif correct == "urgent" and category != "urgent":
            reward_value = -1.5
            reason = "Urgent email misclassified"
        elif correct == "spam" and category == "normal":
            reward_value = -0.5
            reason = "Spam treated as normal"
        elif correct in ["billing", "support"] and category in ["billing", "support"]:
            reward_value = 0.5
            reason = "Close — right intent, wrong category"
        else:
            reward_value = -1.0
            reason = "Wrong classification"

        reward = Reward(
            value=reward_value,
            reason=reason,
            correct_label=correct,
            predicted_label=category
        )

        self.history.append({
            "step": self.current_step,
            "email": email,
            "predicted": category,
            "correct": correct,
            "reward": reward_value
        })

        self.score += reward_value
        self.current_step += 1
        done = self.current_step >= self.max_emails

        return self._get_obs().model_dump(), reward_value, done, False, {
            "reward_detail": reward.model_dump(),
            "score": self.score
        }

    def state(self):
        return {
            "current_step": self.current_step,
            "total_steps": self.max_emails,
            "score": self.score,
            "history": self.history
        }

    def _get_obs(self):
        if self.current_step >= len(self.emails):
            return Observation(
                subject="", body="", sender="",
                step=self.current_step,
                total_steps=self.max_emails
            )
        email = self.emails[self.current_step]
        return Observation(
            subject=email["subject"],
            body=email["body"],
            sender=email["sender"],
            step=self.current_step,
            total_steps=self.max_emails
        )