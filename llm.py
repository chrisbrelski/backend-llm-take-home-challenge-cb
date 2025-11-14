from ollama import chat

def getLLMAnalysis(inputText): 

    prompt = """Given the text provided by a company brand, analyze the text and assess it, 
    assigning scores for the following attributes:

    warmth: 0 to 1,
    seriousness: 0 to 1,
    technicality: 0 to 1,
    formality: 0 to 1,
    playfulness: 0 to 1. 
    Format the result in a JSON structure with the attributes as keys.
    """

    response = chat(
        model="gemma3",
        messages=[
            {
                "role": "user",
                "content": prompt + inputText
            }
        ]
    )

    # Parse the LLM response to get JSON string.
    response = response['message']['content']
    print("LLM response: ")
    print(response)

    jsonPortion = response.split("```json\n")[1].split("\n")
    jsonPieces = jsonPortion[:7] # First seven elems.

    jsonString = "".join(jsonPieces)
    print("Parsed LLM response: JSON string: ")
    print(jsonString)

    return jsonString
