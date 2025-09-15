import wikipedia

def get_wiki_fallback(question: str) -> str:
    try:
        summary = wikipedia.summary(question, sentences=2)
        return summary
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Your question is ambiguous. Did you mean: {', '.join(e.options[:5])}?"
    except wikipedia.exceptions.PageError:
        return "Wikipedia page not found."
    except Exception as e:
        return f"Error fetching from Wikipedia: {e}"

# Example usage
if __name__ == "__main__":
    print(get_wiki_fallback("International Space Station"))
