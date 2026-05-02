class Text(str):
    def __new__(cls, content=""):
        return super().__new__(cls, str(content))

    def __str__(self):
        s = super().__str__()

        # Escape characters
        s = s.replace("&", "&amp;")
        s = s.replace("<", "&lt;")
        s = s.replace(">", "&gt;")
        s = s.replace('"', "&quot;")

        # Replace newline
        s = s.replace("\n", "\n<br />\n")

        return s

def __main__():
    t1  = Text(123)
    t2 = t1
    print(type(t2))
    
if __name__ == "__main__":
    __main__()