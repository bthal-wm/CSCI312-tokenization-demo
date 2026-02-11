# Lexical Analysis: How the Compiler Tokenizes C Code

This demonstration shows how the **lexer (scanner)** breaks down `simple_math.c` into tokens using pattern matching (regex).

## What is Tokenization?

**Tokenization** is the first phase of compilation. The lexer reads the source code character-by-character and groups them into **tokens**—the basic building blocks of the language.

Think of it like reading English:
- Sentence: "The cat sat on the mat."
- Tokens: ["The", "cat", "sat", "on", "the", "mat", "."]

For programming languages:
- Code: `int x = 5;`
- Tokens: [`int`, `x`, `=`, `5`, `;`]

---

## Token Categories

The lexer classifies each token into categories:

| **Category** | **Description** | **Examples from simple_math.c** |
|--------------|-----------------|----------------------------------|
| **KEYWORD** | Reserved words | `int`, `return`, `if`, `while` |
| **IDENTIFIER** | Variable/function names | `double_sum`, `main`, `a`, `b`, `sum`, `result` |
| **INTEGER_LITERAL** | Integer constants | `5`, `3`, `2` |
| **STRING_LITERAL** | Text in quotes | `"double_sum(%d, %d) = %d\n"` |
| **OPERATOR** | Mathematical/logical ops | `+`, `*`, `=` |
| **PUNCTUATION** | Delimiters | `(`, `)`, `{`, `}`, `;`, `,` |
| **PREPROCESSOR** | Compiler directives | `#include` |
| **COMMENT** | Code comments (usually discarded) | `/* ... */`, `//` |

---

## Regular Expressions for Token Patterns

Each token category can be described with a **regular expression** (regex):

```python
# Token patterns using regex
PATTERNS = {
    'KEYWORD':           r'\b(int|void|return|if|else|while|for|char|float|double|include|printf)\b',
    'IDENTIFIER':        r'\b[a-zA-Z_][a-zA-Z0-9_]*\b',
    'INTEGER_LITERAL':   r'\b\d+\b',
    'STRING_LITERAL':    r'"([^"\\]|\\.)*"',
    'OPERATOR':          r'[+\-*/%=<>!&|]+',
    'PUNCTUATION':       r'[(){}\[\];,.]',
    'PREPROCESSOR':      r'#\w+',
    'WHITESPACE':        r'\s+',
    'COMMENT_MULTI':     r'/\*.*?\*/',
    'COMMENT_SINGLE':    r'//.*',
}
```

### Regex Breakdown

| **Pattern** | **What It Matches** | **Example** |
|-------------|---------------------|-------------|
| `\b(int\|void\|return)\b` | Keywords (word boundaries) | `int`, `return` |
| `[a-zA-Z_][a-zA-Z0-9_]*` | Identifiers (letter/underscore + alphanumeric) | `double_sum`, `x`, `_temp` |
| `\d+` | Integer literals (one or more digits) | `5`, `42`, `0` |
| `"([^"\\]\|\\.)*"` | String literals (text in quotes, handle escapes) | `"hello"`, `"a\nb"` |
| `[+\-*/=]` | Operators (arithmetic, assignment) | `+`, `*`, `=` |
| `[(){};,]` | Punctuation (delimiters) | `(`, `)`, `;` |

---

## Tokenizing `simple_math.c`

Let's analyze the `double_sum` function line by line:

### Original Code:
```c
int double_sum(int a, int b) {
    int sum = a + b;
    int result = sum * 2;
    return result;
}
```

### Token Stream:

```
Line 1: int double_sum(int a, int b) {
───────────────────────────────────────
KEYWORD          int
IDENTIFIER       double_sum
PUNCTUATION      (
KEYWORD          int
IDENTIFIER       a
PUNCTUATION      ,
KEYWORD          int
IDENTIFIER       b
PUNCTUATION      )
PUNCTUATION      {

Line 2:     int sum = a + b;
─────────────────────────────
KEYWORD          int
IDENTIFIER       sum
OPERATOR         =
IDENTIFIER       a
OPERATOR         +
IDENTIFIER       b
PUNCTUATION      ;

Line 3:     int result = sum * 2;
──────────────────────────────────
KEYWORD          int
IDENTIFIER       result
OPERATOR         =
IDENTIFIER       sum
OPERATOR         *
INTEGER_LITERAL  2
PUNCTUATION      ;

Line 4:     return result;
───────────────────────────
KEYWORD          return
IDENTIFIER       result
PUNCTUATION      ;

Line 5: }
─────────
PUNCTUATION      }
```

### String Literal Example:
```c
printf("double_sum(%d, %d) = %d\n", x, y, answer);
```

**Tokens:**
```
IDENTIFIER       printf
PUNCTUATION      (
STRING_LITERAL   "double_sum(%d, %d) = %d\n"
PUNCTUATION      ,
IDENTIFIER       x
PUNCTUATION      ,
IDENTIFIER       y
PUNCTUATION      ,
IDENTIFIER       answer
PUNCTUATION      )
PUNCTUATION      ;
```

---

## How the Lexer Works

### Algorithm (Simplified):

```python
def tokenize(source_code):
    position = 0
    tokens = []
    
    while position < len(source_code):
        # Try to match each pattern at current position
        for token_type, pattern in PATTERNS.items():
            match = regex.match(pattern, source_code[position:])
            if match:
                lexeme = match.group(0)
                tokens.append(Token(token_type, lexeme))
                position += len(lexeme)
                break
        else:
            # No pattern matched - lexical error!
            raise LexicalError(f"Invalid character at position {position}")
    
    return tokens
```

### Process:
1. **Start at beginning** of source code
2. **Try each regex pattern** at current position
3. **First match wins** → create token
4. **Advance position** by length of matched text
5. **Repeat** until end of file

### Challenges:
- **Longest match rule**: `int` vs `integer` → match `integer` (longer)
- **Keywords vs identifiers**: `int` is a keyword, not an identifier
- **Whitespace**: Usually ignored (but important for separating tokens)
- **Order matters**: Check keywords BEFORE identifiers

---

## Interactive Demo: Python Tokenizer

Run the included `tokenize_demo.py` to see tokenization in action:

```bash
python tokenize_demo.py simple_math.c
```

**Output:**
```
Token:  KEYWORD        'int'
Token:  IDENTIFIER     'double_sum'
Token:  PUNCTUATION    '('
Token:  KEYWORD        'int'
Token:  IDENTIFIER     'a'
...
```

The script highlights:
- Each token and its category
- Line and column information
- How regex patterns match

---

## Try It Yourself

### Exercise 1: Token Counting
Count each token category in `simple_math.c`:
- How many keywords?
- How many identifiers?
- How many operators?

### Exercise 2: Regex Practice
Write regex patterns for:
- **Float literals**: `3.14`, `0.5`, `.7`, `2.`
- **Hex integers**: `0x1A`, `0xFF`
- **C-style comments**: `/* comment */`

### Exercise 3: Lexical Errors
What happens if the lexer encounters:
```c
int @x = 5;  // '@' is not valid in C
```

Where does tokenization fail?

### Exercise 4: Ambiguous Tokens
How does the lexer distinguish:
- `int` (keyword) vs `integer` (identifier)?
- `==` (equality) vs `=` (assignment)?
- `>>` (right shift) vs `>` `>` (two separate operators)?

**Hint:** Longest match rule + pattern order!

---

## Connection to Compilation

```
Source Code → [LEXER] → Token Stream → [PARSER] → Parse Tree → ...
```

**What we just did:** The LEXER phase
**Next step:** The PARSER uses these tokens to build a syntax tree

### Example:
**Code:** `int sum = a + b;`

**Tokens:** [`int`, `sum`, `=`, `a`, `+`, `b`, `;`]

**Parser builds tree:**
```
      =
     / \
  sum   +
       / \
      a   b
```

---

## Flex/Lex Example

Professional compilers use tools like **flex** or **lex** to generate lexers from regex specifications:

```lex
/* lex specification for C tokens */
%%
"int"           { return KEYWORD; }
"return"        { return KEYWORD; }
[a-zA-Z_][a-zA-Z0-9_]*  { return IDENTIFIER; }
[0-9]+          { return INTEGER; }
"+"             { return PLUS; }
"="             { return ASSIGN; }
";"             { return SEMICOLON; }
[ \t\n]         { /* ignore whitespace */ }
%%
```

Run `flex` on this specification → generates C code for a lexer!

---

## Key Takeaways

1. **Lexical analysis is pattern matching** - Using regex to recognize token types
2. **Tokens are the atoms of programming** - Everything is built from tokens
3. **Categories matter** - Keywords, identifiers, operators, literals, etc.
4. **Regex is powerful** - Can describe complex patterns concisely
5. **First stage of compilation** - Converts text → structured token stream

### The Big Picture:
When you write `int x = 5;`, the compiler:
1. **Lexer** breaks it into: [`int`, `x`, `=`, `5`, `;`]
2. **Parser** checks if it's valid syntax
3. **Semantic analyzer** checks if types match
4. **Code generator** produces assembly

**You just learned step 1!**

---

## Additional Resources

- Try the regex practice demo in `regex_examples.py`
- Scott textbook: Chapter 2.1-2.2 (Scanning)
- Online regex tester: [regex101.com](https://regex101.com)
