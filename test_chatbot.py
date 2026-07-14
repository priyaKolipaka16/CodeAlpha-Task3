import unittest

from chatbot import get_reply, is_exit_command


class ChatbotTests(unittest.TestCase):
    def test_greeting_reply(self) -> None:
        self.assertEqual(get_reply("hello"), "Hi!")

    def test_how_are_you_reply(self) -> None:
        self.assertEqual(get_reply("how are you"), "I'm fine, thanks!")

    def test_goodbye_reply(self) -> None:
        self.assertEqual(get_reply("bye"), "Goodbye!")

    def test_unknown_reply(self) -> None:
        self.assertEqual(get_reply("what's up?"), "Sorry, I didn't understand that.")

    def test_help_reply(self) -> None:
        self.assertIn("I can:", get_reply("help"))

    def test_exit_command(self) -> None:
        self.assertTrue(is_exit_command("exit"))
        self.assertTrue(is_exit_command("buye"))
        self.assertFalse(is_exit_command("hello"))


if __name__ == "__main__":
    unittest.main()
