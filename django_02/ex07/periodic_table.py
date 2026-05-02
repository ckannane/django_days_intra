import os

INPUT_FILE = "periodic_table.txt"
OUTPUT_FILE = "periodic_table.html"


def parse_file():
    if not os.path.exists(INPUT_FILE):
        print("Error: periodic_table.txt not found")
        return None

    rows = 7
    cols = 18

    # Create empty 7x18 grid
    table = [[None for _ in range(cols)] for _ in range(rows)]

    current_row = -1

    with open(INPUT_FILE, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            # Split name and attributes
            name, data = line.split(" = ")

            attributes = {}
            for item in data.split(", "):
                key, value = item.split(":")
                attributes[key.strip()] = value.strip()

            position = int(attributes["position"])

            # New row when position resets to 0
            if position == 0:
                current_row += 1

            table[current_row][position] = {
                "name": name.strip(),
                "number": attributes["number"],
                "small": attributes["small"],
                "molar": attributes["molar"],
                "electron": attributes["electron"],
            }

    return table


def generate_html(table):
    html = """<!DOCTYPE html>
        <html>
        <head>
        <meta charset="UTF-8">
        <title>Periodic Table</title>
        <style>
        body { font-family: Arial, sans-serif; }
        table { border-collapse: collapse; margin: 20px auto; }
        td {
            padding: 8px;
            width: 120px;
            height: 100px;
            vertical-align: top;
        }
        td.fill {
            color: white;
            background-color: #4CAF50;
            border: 3px solid white;
            padding: 8px;
            width: 120px;
            height: 100px;
            vertical-align: top;
        }
        td.fill:hover {
            background-color: #45a049;
        }
        h2 { margin: 0; }
        h4 { margin: 0 0 5px 0; }
        ul { margin: 0; padding-left: 15px; }
        </style>
            </head>
            <body>
            <table>
            """
    
    for row in table:
            html += "<tr>\n"
            for cell in row:
                if cell:
                    html += f"""
            <td class=\"fill\">
            <h2>{cell['small']}</h2>
            <h4>{cell['name']}</h4>
            <ul>
            <li>No {cell['number']}</li>
            <li>{cell['molar']}</li>
            </ul>
            </td>
            """
                else:
                    html += "<td></td>\n"
            html += "</tr>\n"
    
    html += """
            </table>
            </body>
            </html>
            """

    with open(OUTPUT_FILE, "w") as file:
        file.write(html)


def main():
    table = parse_file()
    if table:
        generate_html(table)
        print("periodic_table.html created successfully")


if __name__ == "__main__":
    main()
