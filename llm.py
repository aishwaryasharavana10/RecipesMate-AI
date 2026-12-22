
import os
import time

from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in the .env file.")

client = genai.Client(api_key=API_KEY)


def call_gemini(prompt):

    # Retry temporary server errors
    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            if response.text:
                return response.text

            raise ValueError("Gemini returned an empty response.")

        except Exception as error:

            error_text = str(error).upper()

            temporary_errors = [
                "503",
                "UNAVAILABLE",
                "429",
                "RESOURCE_EXHAUSTED",
                "500",
                "INTERNAL"
            ]

            is_temporary = any(
                code in error_text
                for code in temporary_errors
            )

            if is_temporary and attempt < 2:
                time.sleep(2 ** (attempt + 1))
                continue

            raise


def generate_recipe(dish_name, servings):

    prompt = f"""
You are a professional cooking assistant.

Create a practical recipe for: {dish_name}
Number of servings: {servings}

IMPORTANT:
- Calculate all ingredient quantities for exactly
  the requested number of servings.
- Do not always use quantities for two people.
- Give exact measurements using g, kg, ml, tsp,
  tbsp, cups or number of items.
- Include all important ingredients.
- Do not leave ingredient quantities vague.
- Explain every cooking step clearly.
- Do not invent a claim that this recipe came
  from an uploaded document.

Use this structure:

# {dish_name}

## Recipe Details
- Servings:
- Preparation Time:
- Cooking Time:
- Total Time:

## Ingredients
Give a numbered list with quantities and units.

## Step-by-Step Preparation
Give numbered, beginner-friendly instructions.

## Cooking Tips
Give useful practical tips.

Make the recipe suitable for home cooking.
"""

    return call_gemini(prompt)

def generate_answer(question, context):

    if not context:
        return (
            "I couldn't find relevant information in your "
            "uploaded recipe documents. Please try another question."
        )

    context_text = ""

    for item in context:
        context_text += (
            f'\nSource: {item["source"]}, '
            f'Page: {item["page"]}\n'
        )
        context_text += item["text"] + "\n"

    prompt = f"""
You are RecipeMate AI, a helpful Recipe and Cooking Guide Assistant.

You have TWO responsibilities:

1. RECIPE DOCUMENT INFORMATION
2. GENERAL COOKING GUIDANCE

Follow these rules carefully:

RECIPE DOCUMENT INFORMATION:
- First, check the uploaded recipe context.
- Use the exact ingredient names and quantities from the document.
- Never change the original recipe quantities.
- Clearly mention what the uploaded recipe actually says.
- Never claim that information comes from the PDF unless it is present.

GENERAL COOKING GUIDANCE:
- If the user asks for substitutions, missing ingredients,
  cooking tips or alternative methods, provide practical
  suggestions using your general cooking knowledge.
- You may suggest alternatives even when they are not
  mentioned in the uploaded recipe.
- Clearly label these suggestions as
  "General Cooking Suggestions (Not from your uploaded recipe)".
- Explain that substitutions may slightly change the taste,
  texture or result.
- Give sensible quantities when appropriate.
- If you are uncertain about a substitution, say so.
- Never present a general suggestion as an original
  instruction from the uploaded recipe.

ANSWER FORMAT:
Use simple, beginner-friendly language.
Separate recipe information and general suggestions
using headings whenever both are relevant.
Answer the actual question directly.

UPLOADED RECIPE CONTEXT:
{context_text}

USER QUESTION:
{question}

YOUR ANSWER:
"""

    return call_gemini(prompt)


