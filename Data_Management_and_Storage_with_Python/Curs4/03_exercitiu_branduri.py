html = """
<!DOCTYPE html>
<html>
<head>
    <title>My Favorite Brands</title>
</head>
<body>

    <h1>My Top 3 Favorite Brands</h1>

    <ol>
        <li>
            <p>Adidas - My favorite brand for sportswear.</p>
            <img src="https://www.logotypes.dev/adidas" width="150">
        </li>

        <li>
            <p>Nike - My favorite brand for sneakers.</p>
            <img src="https://www.logotypes.dev/nike" width="150">
        </li>

        <li>
            <p>Puma - A great brand for sports and fashion.</p>
            <img src="https://www.logotypes.dev/puma" width="150">
        </li>
    </ol>

</body>
</html>
"""

with open("03_exercitiu_branduri.html", "w") as file:
    file.write(html)

print("HTML file a fost creat cu succes!")