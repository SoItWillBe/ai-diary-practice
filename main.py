import analyzer

if __name__ == "__main__":
    user_prompt = "i'm so lazy today... it's impossible to start do anything"
    prompt = analyzer.prepare_prompt("./prompt.md", user_prompt)
    ai = analyzer.run_openai(prompt)
    print(ai)