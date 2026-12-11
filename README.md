# HTML File Validator
## 1. Introduction
The HTML File Validator is a Python project developed to check whether an HTML file follows the required structure and whether its tags are properly opened and closed.

While working on this project, I learned how different data structures and programming concepts can be used to solve a practical problem. In particular, I used a tokenizer to read and separate HTML content into tokens and a stack to check the order of opening and closing tags.

The main goal of the project is to identify common HTML structure errors and display a helpful message showing where the problem occurs.
## 2. Project Features

The validator checks the following:

- Whether the HTML file contains a valid DOCTYPE declaration.
- Whether there is only one HTML root element.
- Whether the HEAD and BODY elements are present and in the correct order.
- Whether opening and closing tags are properly matched.
- Whether tags are nested in the correct order.
- Whether void elements such as `img`, `br`, `hr`, `meta`, `link`, and `input` are handled correctly.
- Whether attributes have quoted values.
- Whether comments and text are handled according to the project requirements.
- Whether errors are reported with their corresponding line numbers whenever possible.

The program also reports the first validation error it encounters instead of displaying several errors at once.

## 3. Technologies Used

- **Python:** Used to implement the validator.
- **Regular Expressions:** Used to recognize tag names and check attribute formats.
- **Stack:** Used to keep track of opening tags and compare them with closing tags.

## 4. Project Structure

The project is organized into four main files:

```text
HTML_File_Validator/
│
├── sample.html
├── stack.py
├── tokenizer.py
└── validator.py
```

**validator.py**

Contains the main validation logic. It checks the HTML structure, tag matching, DOCTYPE declaration, and other project requirements.

**tokenizer.py**

Reads the HTML source and separates it into different tokens, such as opening tags, closing tags, comments, DOCTYPE declarations, and text. It also keeps track of line numbers.

**stack.py**

Contains the Stack class, which provides the basic operations needed to store and remove opening tags during validation.

**sample.html**

A sample HTML document used to test the validator.

## 5. How the Program Works

The program follows a simple process:

1. The user provides the path to an HTML file.
2. The program reads the file using UTF-8 encoding.
3. The Tokenizer processes the source code and creates a list of tokens.
4. The Validator examines the tokens one by one.
5. When an opening tag is found, it is pushed onto the stack unless it is a void element.
6. When a closing tag is found, it is compared with the tag at the top of the stack.
7. If the tags do not match or the document structure is incorrect, the validator reports an error.
8. If all checks are passed, the program displays a successful validation message.

## 6. How to Run the Program

Make sure Python is installed on your computer and that all project files are in the same folder.

Open the terminal in the project directory and run:

```bash
python validator.py sample.html
```

You can also provide the path to another HTML file:

```bash
python validator.py myfile.html
```

If the HTML document passes all validation checks, the program displays:

```text
HTML validation successful!
All tags are properly matched.
```

If an error is found, the program displays an error message explaining the problem.

## 7. Testing

I tested the program using both valid and invalid HTML documents.

Some of the cases I tested include:

- Properly nested HTML elements.
- Missing closing tags.
- Mismatched opening and closing tags.
- Missing DOCTYPE declarations.
- Multiple HTML root elements.
- Missing HEAD or BODY elements.
- Invalid attribute values.
- Void elements without closing tags.
- Unexpected text outside the HTML root.

These tests helped me check whether the validator could recognize different types of HTML errors.

## 8. What I Learned

Working on this project helped me understand how a stack works in a practical situation, especially the Last In, First Out (LIFO) principle.

I also gained experience working with classes, objects, regular expressions, file handling, and separating a program into smaller modules.

One of the most useful things I learned was how the Tokenizer, Stack, and Validator work together. Each part has its own responsibility, but they contribute to solving the same problem.

## 9. Conclusion

The HTML File Validator is a small project, but it gave me an opportunity to apply data structures and programming concepts to a real problem.

Through its development, I improved my understanding of stacks, tokenization, and HTML structure validation. It also helped me practice writing organized Python code and testing different possible inputs.

Overall, the project helped me connect the theoretical concepts learned in class with their practical implementation.