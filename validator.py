
import re
import sys

from tokenizer import Tokenizer
from stack import Stack


class Validator:

    VOID_ELEMENTS = {
        "br", "hr", "img", "meta", "link", "input"
    }

    STRUCTURAL_ELEMENTS = {
        "html", "head", "body"
    }

    def __init__(self, tokens):
        self.tokens = tokens
        self.stack = Stack()
        self.error = None

        self.doctype_seen = False
        self.html_seen = False
        self.html_closed = False

        self.head_seen = False
        self.body_seen = False

    def report_error(self, message):
        self.error = message
        return False

    def get_tag_name(self, token):
        content = token.content

        if token.token_type == "CLOSING_TAG":
            match = re.fullmatch(
                r"</\s*([A-Za-z][A-Za-z0-9:-]*)\s*>",
                content
            )

            if not match:
                self.report_error(
                    f"Malformed closing tag at line {token.line}"
                )
                return None

            return match.group(1).lower()

        match = re.fullmatch(
            r"<([A-Za-z][A-Za-z0-9:-]*)(.*?)>",
            content,
            re.DOTALL
        )

        if not match:
            self.report_error(
                f"Malformed opening tag at line {token.line}"
            )
            return None

        tag_name = match.group(1)
        attributes = match.group(2)

        
        pattern = re.compile(
            r"""\s+[A-Za-z_:][A-Za-z0-9:._-]*\s*=\s*
                (?:"[^"]*"|'[^']*')""",
            re.VERBOSE
        )

        position = 0

        while position < len(attributes):
            if attributes[position:].strip() == "":
                break

            attribute_match = pattern.match(
                attributes, position
            )

            if not attribute_match:
                self.report_error(
                    f"Invalid attribute in <{tag_name}> "
                    f"at line {token.line}. "
                    "Attribute values must be quoted."
                )
                return None

            position = attribute_match.end()

        return tag_name.lower()

    def validate_tags(self):
        for token in self.tokens:

            
            if token.token_type == "DOCTYPE":

                if self.doctype_seen:
                    return self.report_error(
                        f"Multiple DOCTYPE declarations at line {token.line}"
                    )

                if self.html_seen:
                    return self.report_error(
                        f"DOCTYPE must appear before HTML at line {token.line}"
                    )

                if token.content.strip().lower() != "<!doctype html>":
                    return self.report_error(
                        f"Invalid DOCTYPE at line {token.line}"
                    )

                self.doctype_seen = True
                continue

            
            if token.token_type == "COMMENT":
                continue

            
            if token.token_type == "TEXT":

                if self.stack.is_empty():
                    if token.content.strip():
                        return self.report_error(
                            f"Text outside HTML root at line {token.line}"
                        )

                elif self.stack.peek()[0] == "html":
                    if token.content.strip():
                        return self.report_error(
                            f"Unexpected text directly inside HTML "
                            f"at line {token.line}"
                        )

                continue

            
            if token.token_type == "OPENING_TAG":

                tag_name = self.get_tag_name(token)

                if tag_name is None:
                    return False

            
                if tag_name == "html":

                    if self.html_seen:
                        return self.report_error(
                            f"Multiple HTML roots at line {token.line}"
                        )

                    if not self.doctype_seen:
                        return self.report_error(
                            f"Missing DOCTYPE before HTML at line {token.line}"
                        )

                    if not self.stack.is_empty():
                        return self.report_error(
                            f"HTML root in an invalid position at line {token.line}"
                        )

                    self.html_seen = True

                    self.stack.push(
                        (tag_name, token.line)
                    )

                    continue

                
                if tag_name in {"head", "body"}:

                    if (
                        self.stack.is_empty()
                        or self.stack.peek()[0] != "html"
                    ):
                        return self.report_error(
                            f"<{tag_name}> must be a direct child "
                            f"of <html> at line {token.line}"
                        )

                    if tag_name == "head":

                        if self.head_seen or self.body_seen:
                            return self.report_error(
                                f"Invalid HEAD position at line {token.line}"
                            )

                        self.head_seen = True

                    else:

                        if not self.head_seen:
                            return self.report_error(
                                f"BODY must appear after HEAD "
                                f"at line {token.line}"
                            )

                        if self.body_seen:
                            return self.report_error(
                                f"Multiple BODY elements at line {token.line}"
                            )

                        self.body_seen = True

                    self.stack.push(
                        (tag_name, token.line)
                    )

                    continue

        
                if self.stack.is_empty():
                    return self.report_error(
                        f"Element <{tag_name}> outside HTML "
                        f"at line {token.line}"
                    )

                if self.stack.peek()[0] == "html":
                    return self.report_error(
                        f"Unexpected direct child <{tag_name}> "
                        f"inside HTML at line {token.line}"
                    )

                if tag_name in self.STRUCTURAL_ELEMENTS:
                    return self.report_error(
                        f"Structural tag <{tag_name}> "
                        f"in an invalid position at line {token.line}"
                    )

                
                if tag_name not in self.VOID_ELEMENTS:
                    self.stack.push(
                        (tag_name, token.line)
                    )

            elif token.token_type == "CLOSING_TAG":

                tag_name = self.get_tag_name(token)

                if tag_name is None:
                    return False

                if tag_name in self.VOID_ELEMENTS:
                    return self.report_error(
                        f"Void element <{tag_name}> "
                        f"must not have a closing tag at line {token.line}"
                    )

                if self.stack.is_empty():
                    return self.report_error(
                        f"Unexpected closing tag </{tag_name}> "
                        f"at line {token.line}"
                    )

                opening_tag = self.stack.peek()

                if opening_tag[0] != tag_name:
                    return self.report_error(
                        f"Mismatched closing tag </{tag_name}> "
                        f"at line {token.line}. "
                        f"Expected </{opening_tag[0]}>."
                    )

    
                if tag_name == "html":

                    if not self.head_seen:
                        return self.report_error(
                            f"Missing HEAD element before line {token.line}"
                        )

                    if not self.body_seen:
                        return self.report_error(
                            f"Missing BODY element before line {token.line}"
                        )

                self.stack.pop()

                if tag_name == "html":
                    self.html_closed = True


        if not self.doctype_seen:
            return self.report_error(
                "Missing DOCTYPE declaration."
            )

        if not self.html_seen:
            return self.report_error(
                "Missing HTML root element."
            )

        if not self.stack.is_empty():
            tag_name, line = self.stack.peek()

            return self.report_error(
                f"Unclosed tag <{tag_name}> opened at line {line}."
            )

        if not self.html_closed:
            return self.report_error(
                "HTML root was not properly closed."
            )

        if not self.head_seen:
            return self.report_error(
                "Missing HEAD element."
            )

        if not self.body_seen:
            return self.report_error(
                "Missing BODY element."
            )

        return True



def main():

    if len(sys.argv) != 2:
        print("Usage: python validator.py <html_file>")
        return

    file_path = sys.argv[1]

    try:

        with open(file_path, "r", encoding="utf-8") as file:
            source = file.read()

        tokenizer = Tokenizer(source)
        tokens = tokenizer.tokenize()

        validator = Validator(tokens)

        result = validator.validate_tags()

        if result:
            print("HTML validation successful!")
            print("All tags are properly matched.")
        else:
            print("HTML validation failed!")
            print(validator.error)

    except (OSError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()

