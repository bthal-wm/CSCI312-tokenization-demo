#!/usr/bin/env python3
"""
Simple C Tokenizer Demo
Shows how a lexer breaks down C source code into tokens using regex
"""

import re
import sys
from enum import Enum, auto

class TokenType(Enum):
    """Token categories"""
    KEYWORD = auto()
    IDENTIFIER = auto()
    INTEGER_LITERAL = auto()
    STRING_LITERAL = auto()
    OPERATOR = auto()
    PUNCTUATION = auto()
    PREPROCESSOR = auto()
    WHITESPACE = auto()
    COMMENT = auto()
    NEWLINE = auto()
    UNKNOWN = auto()

class Token:
    """Represents a single token"""
    def __init__(self, token_type, lexeme, line, column):
        self.type = token_type
        self.lexeme = lexeme
        self.line = line
        self.column = column
    
    def __repr__(self):
        return f"Token({self.type.name:15} '{self.lexeme}' at {self.line}:{self.column})"

# Token patterns (order matters!)
TOKEN_PATTERNS = [
    # Comments (must come before operators to avoid matching // as divide)
    (TokenType.COMMENT, r'/\*[\s\S]*?\*/|//.*'),      # /* multi-line */ or // single line
    
    # Preprocessor directives
    (TokenType.PREPROCESSOR, r'#\s*\w+'),        # #include, #define, etc.
    
    # String literals
    (TokenType.STRING_LITERAL, r'"([^"\\]|\\.)*"'),  # "string with \"escapes\""
    
    # Keywords (must come before identifiers)
    (TokenType.KEYWORD, r'\b(int|void|return|if|else|while|for|char|float|double|struct|typedef|const|static|extern|unsigned|signed|long|short)\b'),
    
    # Identifiers
    (TokenType.IDENTIFIER, r'\b[a-zA-Z_][a-zA-Z0-9_]*\b'),
    
    # Numeric literals
    (TokenType.INTEGER_LITERAL, r'\b\d+\b'),     # integers
    
    # Operators (multi-character first, then single-character)
    (TokenType.OPERATOR, r'(\+\+|--|==|!=|<=|>=|&&|\|\||<<|>>|\+=|-=|\*=|/=|%=|&=|\|=|\^=|[+\-*/%=<>!&|^~])'),
    
    # Punctuation
    (TokenType.PUNCTUATION, r'[(){}\[\];,.]'),
    
    # Whitespace (but not newlines)
    (TokenType.WHITESPACE, r'[ \t]+'),
    
    # Newlines (track separately for line counting)
    (TokenType.NEWLINE, r'\n'),
]

# Compile all patterns into one big regex
def compile_patterns():
    """Combine all patterns into a single regex with named groups"""
    pattern_str = '|'.join(f'(?P<{t.name}>{pattern})' for t, pattern in TOKEN_PATTERNS)
    return re.compile(pattern_str)

def tokenize(source_code):
    """
    Tokenize C source code
    
    Args:
        source_code: String containing C source code
    
    Returns:
        List of Token objects
    """
    tokens = []
    regex = compile_patterns()
    
    line = 1
    line_start = 0
    
    for match in regex.finditer(source_code):
        # Find which token type matched
        token_type = TokenType[match.lastgroup]
        lexeme = match.group()
        column = match.start() - line_start + 1
        
        # Create token
        token = Token(token_type, lexeme, line, column)
        tokens.append(token)
        
        # Track line numbers - count newlines in the matched text
        newline_count = lexeme.count('\n')
        if newline_count > 0:
            line += newline_count
            # Find the position after the last newline
            last_newline_pos = lexeme.rfind('\n')
            line_start = match.start() + last_newline_pos + 1
    
    return tokens

def print_tokens(tokens, show_whitespace=False):
    """Print tokens in a readable format"""
    print("\n" + "="*70)
    print("TOKEN STREAM")
    print("="*70 + "\n")
    
    current_line = 1
    
    for token in tokens:
        # Skip whitespace/newlines unless requested
        if not show_whitespace and token.type in (TokenType.WHITESPACE, TokenType.NEWLINE):
            continue
        
        # Print line separator when line changes
        if token.line > current_line:
            print(f"\n--- Line {token.line} ---")
            current_line = token.line
        
        # Print token with color coding (if terminal supports it)
        color_code = {
            TokenType.KEYWORD: '\033[95m',      # Magenta
            TokenType.IDENTIFIER: '\033[94m',    # Blue
            TokenType.INTEGER_LITERAL: '\033[92m',  # Green
            TokenType.STRING_LITERAL: '\033[93m',   # Yellow
            TokenType.OPERATOR: '\033[91m',      # Red
            TokenType.COMMENT: '\033[90m',       # Gray
        }.get(token.type, '')
        reset = '\033[0m' if color_code else ''
        
        print(f"{color_code}{token}{reset}")

def analyze_tokens(tokens):
    """Print statistics about the token stream"""
    from collections import Counter
    
    # Count token types
    type_counts = Counter(token.type for token in tokens)
    
    print("\n" + "="*70)
    print("TOKEN STATISTICS")
    print("="*70 + "\n")
    
    print(f"{'Token Type':<20} {'Count':>10}")
    print("-" * 32)
    
    for token_type in TokenType:
        if token_type in type_counts:
            print(f"{token_type.name:<20} {type_counts[token_type]:>10}")
    
    print("-" * 32)
    print(f"{'TOTAL':<20} {sum(type_counts.values()):>10}")
    
    # Show unique identifiers
    identifiers = {token.lexeme for token in tokens if token.type == TokenType.IDENTIFIER}
    print(f"\nUnique identifiers ({len(identifiers)}): {', '.join(sorted(identifiers))}")
    
    # Show unique keywords
    keywords = {token.lexeme for token in tokens if token.type == TokenType.KEYWORD}
    print(f"Keywords used ({len(keywords)}): {', '.join(sorted(keywords))}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python tokenize_demo.py <source_file.c>")
        print("\nExample:")
        print("  python tokenize_demo.py simple_math.c")
        sys.exit(1)
    
    filename = sys.argv[1]
    
    try:
        with open(filename, 'r') as f:
            source_code = f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        sys.exit(1)
    
    print(f"\nTokenizing: {filename}")
    print("="*70)
    
    # Tokenize the source code
    tokens = tokenize(source_code)
    
    # Print the token stream
    print_tokens(tokens, show_whitespace=False)
    
    # Print statistics
    analyze_tokens(tokens)
    
    print("\n" + "="*70)
    print("DONE!")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()
