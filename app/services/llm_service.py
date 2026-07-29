import httpx

from app.core.config import settings


class LLMService:


    def generate_explanation(
        self,
        borrower_data: dict
    ) -> str:


        prompt = prompt = f"""
        You are a credit risk analyst assistant.

        Answer the analyst question using ONLY the provided borrower data.

        Rules:
        - Do not assume missing information.
        - Do not create new facts.
        - Keep answers concise and auditable.

        Borrower information:

        {borrower_data}


        Analyst question:

        {borrower_data.get("analyst_question")}


        Provide a clear business explanation.
        Keep response under 150 words.
        """


        headers = {
            "Authorization": 
            f"Bearer {settings.LLM_API_TOKEN}",

            "Content-Type":
            "application/json"
        }


        payload = {
            "prompt": prompt
        }


        try:

            response = httpx.post(
                settings.LLM_API_URL + "/llm/query",
                headers=headers,
                json=payload,
                timeout=30
            )


            response.raise_for_status()

            result = response.json()

            return result.get(
                "response",
                "No explanation generated."
            )


        except Exception as e:

            return (
                f"Unable to generate AI explanation. "
                f"Reason: {str(e)}"
            )