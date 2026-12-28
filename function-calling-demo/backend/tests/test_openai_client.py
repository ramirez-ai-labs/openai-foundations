import json
from types import SimpleNamespace
from unittest.mock import Mock

from fastapi.testclient import TestClient

from backend import openai_client
from backend.main import app


def test_call_openai_api_no_functions(monkeypatch):
    create = Mock(return_value=SimpleNamespace(output=[], output_text="Hello."))
    monkeypatch.setattr(openai_client, "OpenAI", Mock(return_value=SimpleNamespace(
        responses=SimpleNamespace(create=create),
    )))

    assert openai_client.call_openai_api({"message": "Hello"}) == {
        "function_call": None, "response": "Hello."
    }
    create.assert_called_once()


def test_chat_executes_tool_and_submits_result(monkeypatch):
    call = SimpleNamespace(type="function_call", name="get_weather", call_id="call_1",
                           arguments='{"location":"Paris"}')
    create = Mock(side_effect=[
        SimpleNamespace(id="resp_1", output=[call]),
        SimpleNamespace(output=[], output_text="Paris is sunny."),
    ])
    monkeypatch.setattr(openai_client, "OpenAI", Mock(return_value=SimpleNamespace(
        responses=SimpleNamespace(create=create),
    )))

    response = TestClient(app).post("/chat", json={"message": "Weather in Paris?"})

    assert response.status_code == 200
    data = response.json()
    assert data["error"] is None
    assert data["response"] == "Paris is sunny."
    result = data["function_call"][0]["result"]
    assert result["location"] == "Paris"
    assert data["function_call"][0]["name"] == "get_weather"
    first, second = (call.kwargs for call in create.call_args_list)
    assert first["input"] == "Weather in Paris?"
    assert second["previous_response_id"] == "resp_1"
    assert second["tools"] == first["tools"]
    output, = second["input"]
    assert output["type"] == "function_call_output"
    assert output["call_id"] == "call_1"
    assert json.loads(output["output"]) == result


def test_final_answer_after_five_tool_turns_is_accepted(monkeypatch):
    call = SimpleNamespace(type="function_call", name="echo", call_id="call_1", arguments="{}")
    create = Mock(side_effect=[
        *(SimpleNamespace(id=f"resp_{i}", output=[call]) for i in range(5)),
        SimpleNamespace(output=[], output_text="Done."),
    ])
    monkeypatch.setattr(openai_client, "OpenAI", Mock(return_value=SimpleNamespace(
        responses=SimpleNamespace(create=create),
    )))
    echo = Mock(return_value={"ok": True})

    result = openai_client.call_openai_api({"message": "Run five calls", "functions_by_name": {"echo": echo}})

    assert result["response"] == "Done."
    assert len(result["function_call"]) == echo.call_count == 5
    assert create.call_count == 6
