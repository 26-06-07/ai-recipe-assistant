from dotenv import load_dotenv

from intake_agent import IntakeAgent
from recipe_agent import RecipeAgent
from nutrition_agent import NutritionAgent
from review_agent import ReviewAgent


def run_recipe_assistant(user_request):

    intake_agent = IntakeAgent()
    recipe_agent = RecipeAgent()
    nutrition_agent = NutritionAgent()
    review_agent = ReviewAgent()

    print("\n🍳 Starting AI Recipe Assistant...\n")

    # Step 1: Understand user's request
    task_brief = intake_agent.run(user_request)

    print("✅ Ingredients and preferences understood.")

    # Step 2: Create recipe
    recipe = recipe_agent.run(task_brief)

    print("✅ Recipe created.")

    # Step 3: Analyze nutrition
    nutrition = nutrition_agent.run(recipe)

    print("✅ Nutrition analyzed.")

    # Step 4: Review and format everything
    final_result = review_agent.run(
        recipe + "\n\nNutrition Information:\n" + nutrition
    )

    return final_result


def main():

    # Load API key from .env
    load_dotenv()

    print("===================================")
    print("       AI RECIPE ASSISTANT")
    print("===================================")

    user_request = input(
        "\nWhat ingredients do you have? "
        "Tell me what recipe you want: "
    )

    if not user_request.strip():
        print("Please enter your ingredients or recipe request.")
        return

    result = run_recipe_assistant(user_request)

    print("\n===================================")
    print("          FINAL RECIPE")
    print("===================================\n")

    print(result)


if __name__ == "__main__":
    main()