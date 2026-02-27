from llm_parser import summarize

def main():
    print("AI Website Summarizer (Gemma + Ollama)")
    url = input("Enter website URL: ")

    result = summarize(url)

    print("\n========= SUMMARY =========\n")
    print(result)

if __name__ == "__main__":
    main()