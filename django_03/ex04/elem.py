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


class Elem:
    class ValidationError(Exception):
        pass

    def __init__(self, tag="div", attr=None, content=None, tag_type="double"):
        self.tag = tag
        self.attr = attr if attr else {}
        self.tag_type = tag_type

        if self.tag_type not in ["double", "simple"]:
            raise Elem.ValidationError

        self.content = []
        if content is not None:
            self._validate_content(content)
            if isinstance(content, list):
                self.content = content
            else:
                self.content = [content]

        if self.tag_type == "simple" and self.content:
            raise Elem.ValidationError

    def _validate_content(self, content):
        if isinstance(content, list):
            for c in content:
                if not isinstance(c, (Elem, Text)):
                    raise Elem.ValidationError
        elif not isinstance(content, (Elem, Text)):
            raise Elem.ValidationError

    def add_content(self, content):
        if self.tag_type == "simple":
            raise Elem.ValidationError

        self._validate_content(content)

        if isinstance(content, list):
            self.content.extend(content)
        else:
            self.content.append(content)

    def __str__(self):
        return self._render(0).rstrip()

    def _render(self, indent):
        space = "  " * indent

        # attributes
        attr_str = ""
        if self.attr:
            attr_str = " " + " ".join(f'{k}="{v}"' for k, v in self.attr.items())

        # simple tag
        if self.tag_type == "simple":
            return f"{space}<{self.tag}{attr_str} />\n"

        # filter empty Text
        filtered = [c for c in self.content if not (isinstance(c, Text) and str(c) == "")]

        # no content
        if not filtered:
            return f"{space}<{self.tag}{attr_str}></{self.tag}>\n"

        result = f"{space}<{self.tag}{attr_str}>\n"

        for elem in filtered:
            if isinstance(elem, Elem):
                result += elem._render(indent + 1)
            else:
                result += "  " * (indent + 1) + str(elem) + "\n"

        result += f"{space}</{self.tag}>\n"
        return result