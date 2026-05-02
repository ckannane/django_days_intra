import sys
import os
import re


def main():
    # Check number of arguments
    if len(sys.argv) != 2:
        print("Error: wrong number of arguments")
        return

    template_file = sys.argv[1]

    # Check file extension
    if not template_file.endswith(".template"):
        print("Error: wrong file extension")
        return

    if not os.path.isfile(template_file):
        print("Error: file does not exist")
        return

    try:
        import settings
    except ImportError:
        print("Error: settings.py not found")
        return

    try:
        with open(template_file, "r") as f:
            content = f.read()
    except Exception:
        print("Error: cannot read file")
        return

    pattern = r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}"

    def replace_variable(match):
        var_name = match.group(1)
        if hasattr(settings, var_name):
            return str(getattr(settings, var_name))
        return match.group(0)

    content = re.sub(pattern, replace_variable, content)

    output_file = template_file.replace(".template", ".html")

    try:
        with open(output_file, "w") as f:
            f.write(content)
    except Exception:
        print("Error: cannot write output file")
        return


if __name__ == "__main__":
    main()