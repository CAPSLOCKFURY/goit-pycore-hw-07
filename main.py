from typing import Callable, Tuple, Dict
from handlers import CommandController
from addressbook import AddressBook

command_controller = CommandController(AddressBook())

commands_registry: Dict[str, Callable[..., str]] = {
    "hello": command_controller.hello_command_handler,
    "add": command_controller.add_command_handler,
    "change": command_controller.change_command_handler,
    "phone": command_controller.phone_command_handler,
    "all": command_controller.all_command_handler,
    "add-birthday": command_controller.add_birthday_command_handler,
    "show-birthday": command_controller.show_birthday_command_handler,
    "upcoming-birthdays": command_controller.upcoming_birthdays_command_handler,
    "close": command_controller.exit_command_handler,
    "exit": command_controller.exit_command_handler,
}

def main():
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: \n")
        command, arguments = parse_input(user_input)
        command_result = call_command(command, arguments)
        print(command_result + "\n")


def parse_input(user_input: str) -> Tuple[str, list[str]]:
    command, *arguments = user_input.split(" ")
    return command.lower(), arguments


def call_command(command_name, arguments) -> str:
    if command_name not in commands_registry:
        return "Invalid command."
    command_handler = commands_registry[command_name]
    return command_handler(*arguments)


if __name__ == "__main__":
    main()
