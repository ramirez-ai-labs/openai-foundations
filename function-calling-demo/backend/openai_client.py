"""Run a tool-calling turn with the OpenAI Responses API."""

import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")
MAX_TOOL_TURNS = 5


def call_openai_api(payload):
    """Ask the model, execute any requested local tools, and return the answer."""
    tools = payload.get("functions", [])
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    response = client.responses.create(
        model=MODEL,
        input=payload.get("message", ""),
        tools=tools,
    )
    called = []
    for turn in range(MAX_TOOL_TURNS + 1):
        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            return {"function_call": called or None, "response": response.output_text}
        if turn == MAX_TOOL_TURNS:
            break

        outputs = []
        for call in calls:
            try:
                args = json.loads(call.arguments)
                result = payload["functions_by_name"][call.name](**args)
                called.append({"name": call.name, "arguments": args, "result": result})
                output = json.dumps(result, default=str)
            except Exception as exc:
                output = json.dumps({"error": str(exc)})
            outputs.append({"type": "function_call_output", "call_id": call.call_id, "output": output})

        response = client.responses.create(
            model=MODEL,
            previous_response_id=response.id,
            input=outputs,
            tools=tools,
        )
    raise RuntimeError("The model exceeded the five tool-call turns allowed for one request.")
