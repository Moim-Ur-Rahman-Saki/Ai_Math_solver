class TextInput:

    def get_input(self):

        print("\nEnter equations (empty line to finish):")

        lines = []

        while True:

            line = input()

            if line.strip() == "":
                break

            lines.append(line)

        return "\n".join(lines)