"""
agent.py — The brain of the CLI tool.

This file contains the agent loop:
  1. Send user message to the AI model
  2. Read the JSON step it returns (START / THINK / TOOL / OUTPUT)
  3. If it's a TOOL step → run the tool → send the result back as OBSERVE
  4. Repeat until the model returns OUTPUT or we hit max_steps

Keeping this in its own file makes it easy to swap the AI model later
without touching the tools or the CLI logic.
"""

import json
import re
import os

from groq import Groq
from dotenv import load_dotenv

from tools import TOOL_MAP
from prompt import SYSTEM_PROMPT

load_dotenv()

# ── Setup ─────────────────────────────────────────────────────────────────────

_api_key = os.getenv("GROQ_API_KEY")
if not _api_key:
    raise EnvironmentError(
        "GROQ_API_KEY not found.\n"
        "Get a free key at https://console.groq.com and add it to your .env file."
    )

client = Groq(api_key=_api_key)
MODEL  = "llama-3.3-70b-versatile"   # best free model on Groq


# ── JSON parser ───────────────────────────────────────────────────────────────

def parse_json(text: str) -> dict:
    """
    Extract a JSON object from the model's response.
    Groq's JSON mode almost always returns clean JSON, but this handles
    edge cases where the model wraps output in markdown code fences.
    """
    text = text.strip()

    # Happy path — model returned clean JSON
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Fallback — strip ```json ... ``` fences
    if "```" in text:
        for chunk in text.split("```"):
            chunk = chunk.strip().lstrip("json").strip()
            try:
                return json.loads(chunk)
            except json.JSONDecodeError:
                continue

    # Last resort — find first { ... } block in the text
    match = re.search(r'\{.*\}', text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass

    # Give up — wrap raw text as a THINK step so the loop can continue
    return {"step": "THINK", "content": text}


# ── Agent loop ────────────────────────────────────────────────────────────────

def run_agent(user_message: str) -> None:
    """
    Core reasoning loop.

    Maintains a conversation history (messages list) just like the reference
    JS code. Each iteration:
      - Sends the full history to the model
      - Reads the JSON step
      - If TOOL → executes it → appends OBSERVE to history
      - If OUTPUT → prints result and stops
    """

    # Start conversation: system prompt + first user message
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user",   "content": user_message},
    ]

    print()

    for step_number in range(60):   # safety cap — max 60 back-and-forth turns

        # ── Call the AI ───────────────────────────────────────────────────────
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            response_format={"type": "json_object"},  # forces valid JSON output
            temperature=0.3,
            max_tokens=4096,
        )
        reply = response.choices[0].message.content

        # Add model's reply to history so it remembers what it said
        messages.append({"role": "assistant", "content": reply})

        # ── Parse the step ────────────────────────────────────────────────────
        parsed = parse_json(reply)
        step   = parsed.get("step", "UNKNOWN")

        # ── Handle each step type ─────────────────────────────────────────────

        if step == "START":
            print(f"  [START]   {parsed.get('content', '')}")
            messages.append({"role": "user", "content": "Continue."})

        elif step == "THINK":
            print(f"  [THINK]   {parsed.get('content', '')}")
            messages.append({"role": "user", "content": "Continue."})

        elif step == "TOOL":
            tool_name = parsed.get("tool_name", "")
            tool_args = parsed.get("tool_args", {})
            print(f"  [TOOL]    {tool_name}({_preview(tool_args)})")

            # Execute the tool and capture result
            if tool_name not in TOOL_MAP:
                result = f"Unknown tool '{tool_name}'. Use one of: {list(TOOL_MAP.keys())}"
            else:
                try:
                    result = TOOL_MAP[tool_name](tool_args)
                except Exception as e:
                    result = f"Tool error: {e}"

            print(f"  [OBSERVE] {_preview(result)}")

            # Feed the result back so the model knows what happened
            messages.append({
                "role": "user",
                "content": json.dumps({"step": "OBSERVE", "content": result})
            })

        elif step == "OUTPUT":
            print(f"\n  [OUTPUT]  {parsed.get('content', '')}\n")
            break   # task complete

        else:
            # Model returned something unexpected — nudge it back on track
            messages.append({
                "role": "user",
                "content": "Please continue. Reply with a valid JSON step: START, THINK, TOOL, or OUTPUT."
            })

    else:
        print("\n  [WARN] Reached 60 steps without finishing — stopping.\n")


# ── Utility ───────────────────────────────────────────────────────────────────

def _preview(value, limit=90) -> str:
    """Shorten long values for terminal display."""
    text = json.dumps(value) if isinstance(value, dict) else str(value)
    return text if len(text) <= limit else text[:limit] + "..."
