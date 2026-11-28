import os
import requests
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found in .env file")


URL = "https://openrouter.ai/api/v1/chat/completions"

# 3. Request headers
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# 4. Request body
body = {
    "model": "openrouter/free",
    "messages": [
        {
            "role": "system",
            "content": "You are a helpful instructor."
        },
        {
            "role": "user",
            "content": "Explain what an API is in simple terms."
        }
    ],
    "temperature": 0.1,
    "max_tokens": 200
}

# 5. Send request and handle response
try:
    response = requests.post(
        URL,
        headers=headers,
        json=body,
        timeout=60
    )

    # Check HTTP status
    response.raise_for_status()

    # Convert JSON to Python dictionary
    data = response.json()

    # Extract generated answer
    answer = data["choices"][0]["message"]["content"]

    print("\nAI Response:")
    print(answer)


    # Display finish reason
    print("Finish reason:", data["choices"][0].get("finish_reason"))

    # Display token usage
    usage = data.get("usage", {})

    print("\nToken Usage:")
    print("Prompt tokens:", usage.get("prompt_tokens"))
    print("Completion tokens:", usage.get("completion_tokens"))
    print("Total tokens:", usage.get("total_tokens"))
    cost = usage.get("cost")
    if cost is not None:
        print(f"Estimated cost: ${float(cost):.8f}")

except requests.exceptions.HTTPError:
    print("HTTP Error:", response.status_code)
    print(response.text)

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.RequestException as error:
    print("Connection Error:", error)

except (KeyError, IndexError, TypeError):
    print("Unexpected response format:")
    print(response.text)
