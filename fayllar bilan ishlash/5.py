with open("source.txt", "r") as src:
    content = src.read()

with open("copy.txt", "r") as dst:
    dst.write(content)
