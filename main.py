# from env.email_triage_env import EmailTriageEnv

# env = EmailTriageEnv(max_emails=5)
# obs, _ = env.reset()

# print("=== Email Triage Env Test ===")
# print(f"First email subject: {obs['subject']}")
# print(f"Total steps: {obs['total_steps']}")

# done = False
# while not done:
#     action = env.action_space.sample()  # random agent for now
#     obs, reward, done, _, info = env.step(action)
#     print(f"Step {obs['step']} | Reward: {reward:.1f} | Score: {info['score']:.1f}")

# print("\nState:", env.state())
# print("\n✅ Environment working correctly!")



# from env.email_triage_env import EmailTriageEnv
# from agent.baseline_agent import LLMAgent
# from grader.grader import run_all_graders

# agent = LLMAgent()

# # Run all 3 graders
# results = run_all_graders(agent.act)

# print("\nFinal Grader Results:")
# for task, score in results.items():
#     print(f"  {task:20s} → {score:.3f}")


# Last one.......
"""
FastAPI server exposing the Email Triage Environment as an API.
Required for HF Spaces deployment and OpenEnv spec compliance.
"""
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from env.email_triage_env import EmailTriageEnv

app = FastAPI(title="Email Triage OpenEnv", version="1.0.0")

# Global environment instance
env = EmailTriageEnv(max_emails=20)

class ActionRequest(BaseModel):
    category: str

class ResetRequest(BaseModel):
    seed: Optional[int] = None
    max_emails: Optional[int] = 20

@app.get("/")
def root():
    return {
        "name": "email-triage-env",
        "version": "1.0.0",
        "description": "OpenEnv Email Triage Environment",
        "endpoints": ["/reset", "/step", "/state", "/health"]
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/reset")
def reset(request: ResetRequest = ResetRequest()):
    global env
    env = EmailTriageEnv(max_emails=request.max_emails or 20)
    obs, _ = env.reset(seed=request.seed)
    return {"observation": obs, "info": {}}

@app.post("/step")
def step(action: ActionRequest):
    obs, reward, done, truncated, info = env.step(action.category)
    return {
        "observation": obs,
        "reward": reward,
        "done": done,
        "truncated": truncated,
        "info": info
    }

@app.get("/state")
def state():
    return env.state()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)