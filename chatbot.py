def is_exit_command(user_input: str) -> bool:
    message = user_input.strip().lower()
    return message in {"bye", "exit", "quit", "buye"}


def get_reply(user_input: str) -> str:
    message = user_input.strip().lower()

    if message in {"hello", "hi", "hey"}:
        return "Hi!"
    if message in {"how are you", "how are you doing"}:
        return "I'm fine, thanks!"
    if message in {"bye", "goodbye", "see you", "exit", "quit", "buye"}:
        return "Goodbye!"
    if message == "help":
        return (
            "I can:\n"
            "• Greet you & have small talk\n"
            "• Tell you the current time & date\n"
            "• Share a joke\n"
            "• Answer basic questions about myself\n"
            "• Keep you company! 😄"
        )
    return "Sorry, I didn't understand that."


def chat() -> None:
    print("==================================================")
    print("    🤖  Welcome to CodeAlphaBot!")
    print("==================================================")
    print("  Chat with me! Type 'bye' or 'exit' to quit.")
    print("  Type 'help' to see what I can do.")
    print()

    while True:
        user_input = input("  You  : ")
        if is_exit_command(user_input):
            print("  Bot  : Goodbye!")
            break

        if user_input.strip().lower() == "help":
            print("  Bot  :")
            print(get_reply(user_input))
        else:
            print(f"  Bot  : {get_reply(user_input)}")


if __name__ == "__main__":
    chat()
