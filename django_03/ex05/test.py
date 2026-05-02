from elements import *


def test_basic_structure():
    print("=== BASIC STRUCTURE ===")
    print(Html([Head(), Body()]))


def test_subject_example():
    print("\n=== SUBJECT EXAMPLE ===")
    page = Html([
        Head([
            Title('"Hello ground!"')
        ]),
        Body([
            H1('"Oh no, not again!"'),
            Img(attr={"src": "http://i.imgur.com/pfp3T.jpg"})
        ])
    ])
    print(page)


def test_text_and_escape():
    print("\n=== TEXT & ESCAPING ===")
    print(P('Hello <world> & "friends"\nNew line'))


def test_lists():
    print("\n=== LISTS ===")
    print(Ul([
        Li("Item 1"),
        Li("Item 2"),
        Li("Item 3")
    ]))


def test_table():
    print("\n=== TABLE ===")
    print(Table([
        Tr([
            Th("Name"),
            Th("Age")
        ]),
        Tr([
            Td("Chafiq"),
            Td("25")
        ])
    ]))


def test_nested_layout():
    print("\n=== NESTED LAYOUT ===")
    print(Div([
        H2("Section Title"),
        P("This is a paragraph inside a div."),
        Span("Inline text here")
    ]))


def test_self_closing():
    print("\n=== SELF CLOSING TAGS ===")
    print(Div([
        P("Line before break"),
        Br(),
        Hr(),
        Img(attr={"src": "image.jpg"})
    ]))


def test_add_content():
    print("\n=== ADD CONTENT ===")
    div = Div()
    div.add_content(P("First paragraph"))
    div.add_content(P("Second paragraph"))
    print(div)


def test_validation_error():
    print("\n=== VALIDATION ERROR TEST ===")
    try:
        # invalid content (int)
        print(P(123))
    except Exception as e:
        print("Caught error:", e)


if __name__ == "__main__":
    test_basic_structure()
    test_subject_example()
    test_text_and_escape()
    test_lists()
    test_table()
    test_nested_layout()
    test_self_closing()
    test_add_content()
    test_validation_error()