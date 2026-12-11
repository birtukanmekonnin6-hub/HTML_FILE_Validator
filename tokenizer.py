
class Token:
    def __init__(self, token_type, content, line):
        self.token_type = token_type
        self.content = content
        self.line = line


class Tokenizer:
    def __init__(self, source):
        self.source = source
        self.tokens = []
        self.line = 1
        self.position = 0

    def tokenize(self):
        while self.position < len(self.source):

            current_char = self.source[self.position]

            if current_char == "<":

                
                if self.source.startswith("<!--", self.position):
                    start = self.position
                    token_line = self.line

                    end = self.source.find("-->", self.position)

                    if end == -1:
                        raise ValueError(f"Unfinished comment at line {token_line}")
                        

                    content = self.source[start:end + 3]
                    self.line += content.count("\n")

                    token = Token("COMMENT", content, token_line)
                    self.tokens.append(token)

                    self.position = end + 3
                    continue

                
                elif self.source[self.position:self.position + 9].upper() == "<!DOCTYPE":
                    start = self.position
                    token_line = self.line

                    end = self.source.find(">", self.position)
                    next_tag = self.source.find("<", self.position + 9)
                    if end == -1 or (next_tag != -1 and next_tag < end):
                        raise ValueError(f"Unfinished DOCTYPE at line {token_line}")
            

                    content = self.source[start:end + 1]
                    if content.strip().lower()!="<!doctype html>":
                        raise ValueError(f"Invalid DOCTYPE at line {token_line}")
                    self.line += content.count("\n")

                    token = Token("DOCTYPE", content, token_line)
                    self.tokens.append(token)

                    self.position = end + 1
                    continue

                
                start = self.position
                token_line = self.line
                quote = None

                while self.position < len(self.source):

                    char = self.source[self.position]

                    if quote is None:
                        if char == '"' or char == "'":
                            quote = char

                        elif char == ">":
                            break

                    elif char == quote:
                        quote = None

                    self.position += 1

                if self.position >= len(self.source):
                    raise ValueError(f"Unfinished markup at line {token_line}")
                

                content = self.source[start:self.position + 1]
                self.line += content.count("\n")

                if self.source[start + 1:start + 2] == "/":
                    token_type = "CLOSING_TAG"
                else:
                    token_type = "OPENING_TAG"

                token = Token(token_type, content, token_line)
                self.tokens.append(token)

                self.position += 1

            else:
                
                start = self.position
                token_line = self.line

                while (self.position < len(self.source)
                       and self.source[self.position] != "<"):
                    self.position += 1

                content = self.source[start:self.position]
                self.line += content.count("\n")

                token = Token("TEXT", content, token_line)
                self.tokens.append(token)

        return self.tokens


