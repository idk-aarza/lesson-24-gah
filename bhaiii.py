from transformers import pipeline
from colorama import Fore, Style, init

init(autoreset=True)

print(Fore.BLUE + "⏳ Loading summarization model (facebook/bart-large-cnn)...")
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_text(text, min_length=50, max_length=150):
    """Perform text summarization using the local model."""
    print(Fore.BLUE + "\n📄 Summarizing your text locally...")
    result = summarizer(text, min_length=min_length, max_length=max_length, do_sample=False)
    return result[0]['summary_text']

if __name__ == "__main__":
    print(Fore.YELLOW + Style.BRIGHT + "👋 Hi there! What's your name?")
    user_name = input("Your name: ").strip()
    if not user_name:
        user_name = "User"
    print(Fore.GREEN + f"Welcome, {user_name}! Let's summarize your text ✨.")

    print(Fore.YELLOW + Style.BRIGHT + "\nPlease enter the text you want to summarize:")
    user_text = input("> ").strip()

    if not user_text:
        print(Fore.RED + "❌ No text provided. Exiting.")
    else:
        print(Fore.YELLOW + "\nChoose your summarization style:")
        print("1. Standard Summary (Quick & concise)")
        print("2. Enhanced Summary (More detailed)")
        style_choice = input("Enter 1 or 2: ").strip()

        if style_choice == "2":
            min_len, max_len = 180, 300
            print(Fore.BLUE + "🔧 Enhanced summarization selected...")
        else:
            min_len, max_len = 110, 225
            print(Fore.BLUE + "⚙️ Using standard summarization settings...")

        summary = summarize_text(user_text, min_length=min_len, max_length=max_len)

        print(Fore.GREEN + Style.BRIGHT + f"\n✅ Summary Output for {user_name}:")
        print(Fore.GREEN + summary)
