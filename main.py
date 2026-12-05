import analyzer
import config

if __name__ == "__main__":
    user_prompt = "i'm so lazy today... it's impossible to start do anything"
    prompt = analyzer.prepare_prompt("./prompt.md", user_prompt)
    ai = analyzer.run_openai(prompt, config.OPENAI_API_KEY)
    print(ai)