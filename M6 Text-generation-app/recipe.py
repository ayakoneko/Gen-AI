# pylint: disable=all
from openai import AzureOpenAI
import os

# configure Azure OpenAI service client
client = AzureOpenAI(
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    api_version="2024-02-01"
)

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

# ----- prompt (ingredients) -----
no_recipes = input("No of recipes (for example, 5): ")
ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")
diet_filter = input("Dietary restriction to exclude (e.g., vegetarian, vegan, gluten-free): ")

prompt = f"""
  Generate {no_recipes} unique recipes using some or all of the following ingredients: 
  {ingredients}

  Requirements for EACH recipe:
  - Must NOT be {diet_filter}
  - Provide a clear recipe title
  - List all ingredients with quantities
  - Give step-by-step cooking instructions
  - Keep instructions concise and easy to follow

  Format the output clearly, separating each recipe.
  """
messages = [{"role": "user", "content": prompt}]

completion = client.chat.completions.create(model=deployment, messages=messages, max_tokens=600, temperature = 0.1)

# print response
print("Recipes:")
print(completion.choices[0].message.content)


# ----- prompt (shopping list) -----
old_prompt_result = completion.choices[0].message.content
prompt_shopping = "Produce a shopping list, and please don't include ingredients that I already have at home: "

new_prompt = f"Given ingredients at home {ingredients} and these generated recipes: {old_prompt_result}, {prompt_shopping}"
messages = [{"role": "user", "content": new_prompt}]
completion = client.chat.completions.create(model=deployment, messages=messages, max_tokens=600, temperature=0)

# print response
print("\n=====Shopping list ======= \n")
print(completion.choices[0].message.content)