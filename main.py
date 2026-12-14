import functions as src
import config as cfg
import commands
import inspect

def main():
    commands_list = [
        command_name
        for command_name, command_object in vars(commands).items()
        if inspect.isfunction(command_object)
    ]

    while cfg.engine:

        src.space(10)
        src.print_header("The Pillow Project")
        src.space(2)

        print("Avalible commands:")
        for _ in commands_list:
            print(f"->  {_}")

        break


    print("Hello world")

if __name__ == "__main__":
    print(f"Started main.py!")
    main()
    pass