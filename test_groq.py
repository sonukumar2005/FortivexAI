
from dotenv import load_dotenv
import cohere
import os

load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
COHERE_MODEL = os.getenv(
    "COHERE_MODEL",
    "command-a-03-2025"
)

if not COHERE_API_KEY:
    raise ValueError("COHERE_API_KEY is missing in .env")

client = cohere.ClientV2(api_key=COHERE_API_KEY)

try:
    # Test a chat completion
    response = client.chat(
        model=COHERE_MODEL,
        messages=[
            {
                "role": "user",
                "content": "Say hello in one sentence."
            }
        ]
    )

    print("COHERE RESPONSE:")
    print(response.message.content[0].text)

    print("\nAPI TEST SUCCESSFUL!")

except Exception as error:
    print("\nCOHERE ERROR:")
    print(type(error).__name__)
    print(str(error))

    if hasattr(error, "status_code"):
        print("STATUS CODE:", error.status_code)