from llm_client import call_llm


class ReviewAgent:

    def run(self, recipe_and_nutrition):

        system_prompt = """
You are a professional food content editor.

Your job is to combine the recipe and nutrition information
into one clean and easy-to-read final answer.

Use this format:

================================
       AI RECIPE ASSISTANT
================================

Recipe Name:

Preparation Time:

Cooking Time:

Ingredients:
- 

Instructions:
1.
2.
3.

Nutrition:
- Calories:
- Protein:
- Carbohydrates:
- Fat:

Healthy Tip:

Chef Tip:

Important:
- Keep the information simple.
- Do not change the recipe.
- Mention that nutrition values are estimates.
"""

        return call_llm(system_prompt, recipe_and_nutrition)