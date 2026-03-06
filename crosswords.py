import requests, webbrowser, os, time


def build_url(day, month, year):
    base_url = "https://firebasestorage.googleapis.com/v0/b/firebase-crosswords-heb.appspot.com/o/crosswords%2Fhe%2Fdaily%2F"
    date_path = f"{year}%2F{month}%2F{day}.json"
    token = "?alt=media&token=16854204-d77e-4739-b9f3-3be105e7019e"

    return base_url + date_path + token



def build_crossword(url):

    response = requests.get(url)
    data = response.json()

    cols = data.get("rows") or data.get("row length")
    rows = data.get("cols") or data.get("col length")
    views = data["views"]

    index = 0

    html = """
    <html>
    <head>
    <style>
        body {
            font-family: Arial;
            background: #f4f6f9;
            padding: 30px;
        }

        table {
            border-collapse: collapse;
            margin: auto;
        }

        td {
            width: 80px;
            height: 80px;
            border: 2px solid black;
            text-align: center;
            vertical-align: middle;
            font-size: 14px;
            background: white;
        }

        .letter { background: #c8e6c9; font-size:22px; font-weight:bold; }
        .clue { background: #e3f2fd; font-weight:bold; }
        .image { background: #fff3e0; font-style:italic; }

    </style>
    </head>
    <body>
    <h2 style="text-align:center;">Crossword</h2>
    <table>
    """

    for r in range(rows):
        html += "<tr>"

        for c in range(cols):

            if index >= len(views):
                cell_content = ""
                css_class = ""
            else:
                cell = views[index]
                index += 1

                cell_type = list(cell.keys())[0]
                content = cell[cell_type]

                if cell_type == "0":
                    cell_content = content["ltr"]
                    css_class = "letter"

                elif cell_type == "1":
                    cell_content = content["qz"]
                    css_class = "clue"

                elif cell_type == "2":
                    cell_content = f"{content['tQz']} -\n- {content['bQz']}"
                    css_class = "clue"

                elif cell_type == "3":
                    cell_content = "🖼 Image"
                    css_class = "image"

                else:
                    cell_content = ""
                    css_class = ""

            html += f'<td class="{css_class}">{cell_content}</td>'

        html += "</tr>"

    html += "</table></body></html>"

    
    file_path = "crossword.html"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)

    chrome_path = "C:/Program Files/Google/Chrome/Application/chrome.exe %s"

    if os.path.exists("C:/Program Files/Google/Chrome/Application/chrome.exe"):
        webbrowser.get(chrome_path).open("file://" + os.path.abspath(file_path))
    else:
        webbrowser.open("file://" + os.path.abspath(file_path))


if __name__ == "__main__":
    which_date = input("today's crossword? (y/n): ")
    if which_date.lower() == 'y':
        today = time.localtime()
        day = today.tm_mday
        month = today.tm_mon
        year = today.tm_year 
        target_url = build_url(day, month, year)
        build_crossword(target_url)   
    else:
        day = input("Enter day (1-31): ")
        month = input("Enter month (1-12): ")
        year = input("Enter year (e.g., 2023): ")
        target_url = build_url(day, month, year)
        build_crossword(target_url)

