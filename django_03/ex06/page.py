from elem import Elem, Text
from elements import *


class Page:
    def __init__(self, root):
        if not isinstance(root, Elem):
            raise Exception("Root must be an Elem")
        self.root = root

    # ================= VALIDATION ================= #

    def is_valid(self):
        return self._validate_node(self.root)

    def _validate_node(self, node):
        allowed = (
            Html, Head, Body, Title, Meta, Img,
            Table, Th, Tr, Td,
            Ul, Ol, Li,
            H1, H2, P, Div, Span,
            Hr, Br, Text
        )

        # Rule 1: allowed types
        if not isinstance(node, allowed):
            return False

        # Apply rules depending on type
        if isinstance(node, Html):
            return self._validate_html(node)

        if isinstance(node, Head):
            return self._validate_head(node)

        if isinstance(node, Body) or isinstance(node, Div):
            return self._validate_body_div(node)

        if isinstance(node, (Title, H1, H2, Li, Th, Td)):
            return self._validate_single_text(node)

        if isinstance(node, P):
            return self._validate_p(node)

        if isinstance(node, Span):
            return self._validate_span(node)

        if isinstance(node, (Ul, Ol)):
            return self._validate_list(node)

        if isinstance(node, Tr):
            return self._validate_tr(node)

        if isinstance(node, Table):
            return self._validate_table(node)

        # recursive check for children
        if isinstance(node, Elem):
            return all(self._validate_node(c) for c in node.content)

        return True

    # ================= RULES ================= #

    def _validate_html(self, node):
        if len(node.content) != 2:
            return False
        return (
            isinstance(node.content[0], Head) and
            isinstance(node.content[1], Body) and
            self._validate_node(node.content[0]) and
            self._validate_node(node.content[1])
        )

    def _validate_head(self, node):
        titles = [c for c in node.content if isinstance(c, Title)]
        if len(titles) != 1:
            return False
        return all(self._validate_node(c) for c in node.content)

    def _validate_body_div(self, node):
        allowed = (H1, H2, Div, Table, Ul, Ol, Span, Text)
        for c in node.content:
            if not isinstance(c, allowed):
                return False
        return all(self._validate_node(c) for c in node.content)

    def _validate_single_text(self, node):
        return (
            len(node.content) == 1 and
            isinstance(node.content[0], Text)
        )

    def _validate_p(self, node):
        return all(isinstance(c, Text) for c in node.content)

    def _validate_span(self, node):
        allowed = (Text, P)
        return all(isinstance(c, allowed) for c in node.content)

    def _validate_list(self, node):
        if not node.content:
            return False
        return all(isinstance(c, Li) for c in node.content)

    def _validate_tr(self, node):
        if not node.content:
            return False

        has_th = any(isinstance(c, Th) for c in node.content)
        has_td = any(isinstance(c, Td) for c in node.content)

        # mutually exclusive
        if has_th and has_td:
            return False

        return all(isinstance(c, (Th, Td)) for c in node.content)

    def _validate_table(self, node):
        if not node.content:
            return False
        return all(isinstance(c, Tr) for c in node.content)

    # ================= DISPLAY ================= #

    def __str__(self):
        if isinstance(self.root, Html):
            return "<!DOCTYPE html>\n" + str(self.root)
        return str(self.root)

    # ================= FILE OUTPUT ================= #

    def write_to_file(self, filename):
        with open(filename, "w") as f:
            if isinstance(self.root, Html):
                f.write("<!DOCTYPE html>\n")
            f.write(str(self.root))