
import requests
import time

from config import (
    OLLAMA_URL,
    MODEL_NAME,
    SYSTEM_PROMPT,
    MAX_HISTORY
)


def get_career_response(message, history=None, language="English"):

    if not message or not message.strip():
        return "Please enter your question."

    if not isinstance(history, list):
        history = []

    lang_instruction = (
        "Reply entirely in Kannada using simple, clear Kannada."
        if language.lower() == "kannada"
        else "Reply entirely in English using simple, clear English."
    )

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT + "\n\n" + lang_instruction
        }
    ]

    # Use only the most recent conversation messages
    for item in history[-MAX_HISTORY:]:

        if not isinstance(item, dict):
            continue

        role = item.get("role")
        content = item.get("content")

        if (
            role in ("user", "assistant")
            and isinstance(content, str)
            and content.strip()
        ):
            messages.append({
                "role": role,
                "content": content.strip()
            })

    messages.append({
        "role": "user",
        "content": message.strip()
    })

    try:
        start_time = time.perf_counter()

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "messages": messages,
                "stream": False,
                "keep_alive": "10m",
                "options": {
                    "temperature": 0.4,
                    "num_predict": 384,
                    "num_ctx": 2048
                }
            },
            timeout=90
        )

        response.raise_for_status()

        result = response.json()

        answer = (
            result.get("message", {})
            .get("content", "")
            .strip()
        )

        elapsed = time.perf_counter() - start_time

        print(
            f"\nCareerPath AI response generated in "
            f"{elapsed:.2f} seconds"
        )

        return answer or "I couldn't generate a response. Please try again."

    except requests.exceptions.ConnectionError:
        return (
            "Cannot connect to Ollama. Make sure Ollama is running."
        )

    except requests.exceptions.Timeout:
        return (
            "The AI is taking longer than expected. "
            "Please try again."
        )

    except requests.exceptions.RequestException as exc:
        print("Ollama request error:", exc)
        return "Ollama request failed. Please check whether Ollama is running."

    except Exception as exc:
        print("Unexpected chatbot error:", exc)
        return "Something went wrong. Please try again."
