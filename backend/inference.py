from ollama import generate, GenerateResponse

def generate_story(theme:str):
    prompt = f"""
    You are professional Story Writer. Your job is to generate a scene Setup and details using the themes mentioned below

    **THEMES**
    {theme}

    **IMPORTANT**
    - Do not generate any NSFW and/or Mature Plots.
    - Do not respond with story that might have a strong dark theme.
    - Generate description of a scene only, not the full story, nor any dialouge.
    - You can assume character yourself.
    - Do not add anything else to the output, just the scene itself.

    """

    response = generate(
        model='llama3.2:3b',
        prompt=prompt,
        options={
            'temprature':0.7,
            'num_ctx':4096,
            'stop': ['<EOT>']
        },
        stream=True
    )

    for chunk in response:
        yield chunk['response']

if __name__ == "__main__":
    for chunk in generate_story('action, romance'):
        print(chunk, end='', flush=True)