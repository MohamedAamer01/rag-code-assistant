from rag_pipeline import generate_code

question = """
Create a Flask API with:
- POST /register
- username
- email
- validation
"""

response = generate_code(question)

print(response)