from elem import Elem, Text


# Helper: auto convert str → Text
def to_text(content):
    if isinstance(content, str):
        return Text(content)
    return content


# Structure
class Html(Elem):
    def __init__(self, content=None):
        super().__init__("html", content=content)


class Head(Elem):
    def __init__(self, content=None):
        super().__init__("head", content=content)


class Body(Elem):
    def __init__(self, content=None):
        super().__init__("body", content=content)


# Metadata
class Title(Elem):
    def __init__(self, content=None):
        super().__init__("title", content=to_text(content))


class Meta(Elem):
    def __init__(self, attr=None):
        super().__init__("meta", attr=attr, tag_type="simple")


# Media
class Img(Elem):
    def __init__(self, attr=None):
        super().__init__("img", attr=attr, tag_type="simple")


# Text / layout
class H1(Elem):
    def __init__(self, content=None):
        super().__init__("h1", content=to_text(content))


class H2(Elem):
    def __init__(self, content=None):
        super().__init__("h2", content=to_text(content))


class P(Elem):
    def __init__(self, content=None):
        super().__init__("p", content=to_text(content))


class Div(Elem):
    def __init__(self, content=None):
        super().__init__("div", content=content)


class Span(Elem):
    def __init__(self, content=None):
        super().__init__("span", content=to_text(content))


# Lists
class Ul(Elem):
    def __init__(self, content=None):
        super().__init__("ul", content=content)


class Ol(Elem):
    def __init__(self, content=None):
        super().__init__("ol", content=content)


class Li(Elem):
    def __init__(self, content=None):
        super().__init__("li", content=to_text(content))


# Tables
class Table(Elem):
    def __init__(self, content=None):
        super().__init__("table", content=content)


class Tr(Elem):
    def __init__(self, content=None):
        super().__init__("tr", content=content)


class Td(Elem):
    def __init__(self, content=None):
        super().__init__("td", content=to_text(content))


class Th(Elem):
    def __init__(self, content=None):
        super().__init__("th", content=to_text(content))


# Self-closing
class Hr(Elem):
    def __init__(self):
        super().__init__("hr", tag_type="simple")


class Br(Elem):
    def __init__(self):
        super().__init__("br", tag_type="simple")