formatters = ["plain", "bold", "italic", "header", "link", "inline-code", "ordered-list", "unordered-list", "new-line"]
special_commands = ["!help", "!done"]

result = ""

while True:
    user_input = input("Choose a formatter: > ")

    if user_input == "!done":
        with open("output.md", "w") as f:
            f.write(result)
        break
    elif user_input == "!help":
        print("Available formatters:", " ".join(formatters))
        print("Special commands:", " ".join(special_commands))
    elif user_input not in formatters:
        print("Unknown formatting type or command")
    else:
        if user_input == "new-line":
            result += "\n"
        elif user_input == "plain":
            text = input("Text: > ")
            result += text
        elif user_input == "bold":
            text = input("Text: > ")
            result += f"**{text}**"
        elif user_input == "italic":
            text = input("Text: > ")
            result += f"*{text}*"
        elif user_input == "inline-code":
            text = input("Text: > ")
            result += f"`{text}`"
        elif user_input == "link":
            label = input("Label: > ")
            url = input("URL: > ")
            result += f"[{label}]({url})"
        elif user_input == "header":
            while True:
                level = int(input("Level: > "))
                if 1 <= level <= 6:
                    break
                print("The level should be within the range of 1 to 6.")
            text = input("Text: > ")
            result += f"{'#' * level} {text}\n"
        elif user_input == "ordered-list":
            while True:
                rows = int(input("Number of rows: > "))
                if rows > 0:
                    break
                print("The number of rows should be greater than zero.")
            for i in range(1, rows + 1):
                row = input(f"Row #{i}: > ")
                result += f"{i}. {row}\n"
        elif user_input == "unordered-list":
            while True:
                rows = int(input("Number of rows: > "))
                if rows > 0:
                    break
                print("The number of rows should be greater than zero.")
            for i in range(1, rows + 1):
                row = input(f"Row #{i}: > ")
                result += f"* {row}\n"
        print(result)