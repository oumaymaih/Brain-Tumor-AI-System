import json
import requests


# --------------------------------------------------
# OLLAMA LLM WRAPPER
# --------------------------------------------------

class OllamaLLM:

    def __init__(
        self,
        model="llama3",
        temperature=0.2
    ):

        self.model = model
        self.temperature = temperature

        self.url = "http://localhost:11434/api/generate"

    # --------------------------------------------------
    # INVOKE
    # --------------------------------------------------

    def invoke(self, prompt: str) -> str:

        try:

            response = requests.post(

                self.url,

                json={

                    "model": self.model,

                    "prompt": prompt,

                    "stream": False,

                    "options": {

                        "temperature": self.temperature
                    }
                }
            )

            # --------------------------------------------------
            # HTTP ERROR
            # --------------------------------------------------

            if response.status_code != 200:

                raise Exception(
                    f"HTTP Error {response.status_code}: {response.text}"
                )

            data = response.json()

            # --------------------------------------------------
            # RESPONSE
            # --------------------------------------------------

            if "response" not in data:

                raise Exception(
                    f"Invalid Ollama response: {data}"
                )

            return data["response"]

        except Exception as e:

            print(f"❌ Ollama invocation error: {e}")

            raise


# --------------------------------------------------
# GET LLM
# --------------------------------------------------

def get_llm():

    """
    Initialise Ollama LLM.
    """

    try:

        llm = OllamaLLM(

            model="llama3",

            temperature=0.2
        )

        # --------------------------------------------------
        # TEST
        # --------------------------------------------------

        test = llm.invoke("ping")

        if not test:

            raise ValueError("Empty response from model")

        print("✅ Ollama LLM initialized")

        return llm

    except Exception as e:

        print(f"❌ LLM initialization error: {e}")

        return None


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    llm = get_llm()

    if llm:

        response = llm.invoke(
            "Return ONLY a JSON object with key hello."
        )

        print("\n================ RESPONSE ================\n")

        print(response)