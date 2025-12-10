import requests
import textwrap

API = "https://www.themealdb.com/api/json/v1/1"

# -------- FUNCTIONS --------#

def search_recipes(ingredient, max_results=5):
    """Search recipes by ingredient, max 5."""
    url = f"{API}/filter.php?i={ingredient}"
    data = requests.get(url).json().get("meals")
    return data[:max_results] if data else []


def recipe_details(meal_id):
    """Get full details of recipe."""
    url = f"{API}/lookup.php?i={meal_id}"
    m = requests.get(url).json()["meals"][0]

    # **********************#
    ingredients = []
    for i in range(1, 21):
        ing = m.get(f"strIngredient{i}")
        meas = m.get(f"strMeasure{i}")
        if ing and ing.strip():
            if meas and meas.strip():
                ingredients.append(f"{ing.strip()} ({meas.strip()})")
            else:
                ingredients.append(ing.strip())

    return {
        "name": m["strMeal"],
        "category": m["strCategory"],
        "area": m["strArea"],
        "instructions": m["strInstructions"],
        "ingredients": ingredients
    }


# -------- MAIN --------#

def main():
    print("===== Recipe Finder (using APIs) =====")
    print("Examples of ingredient input: chicken, garlic, potato, egg, tomato")

    while True:
        ing = input("\nEnter an ingredient to search (or 'q' to quit): ").strip()
        if ing.lower() in ("q", "quit"):
            print("Goodbye!")
            break

        meals = search_recipes(ing)
        if not meals:
            print("No recipes found.")
            continue

        print(f"\nFound {len(meals)} recipes:")
        for i, m in enumerate(meals, 1):
            print(f"{i}. {m['strMeal']} (ID {m['idMeal']})")

        choice = input("\nChoose recipe number for details: ").strip()
        if not choice.isdigit():
            print("Invalid choice.")
            continue

        idx = int(choice)
        if idx < 1 or idx > len(meals):
            print("Invalid number.")
            continue

        meal_id = meals[idx - 1]["idMeal"]
        d = recipe_details(meal_id)

        print("\n======", d["name"], "======")
        print("Category:", d["category"], "| Area:", d["area"])
        print("\nIngredients (Simple):")
        for x in d["ingredients"]:
            print(" -", x)

        print("\nInstructions:\n")
        print(textwrap.fill(d["instructions"], width=80))
        print("=" * 50)



if __name__ == "__main__":
    main()