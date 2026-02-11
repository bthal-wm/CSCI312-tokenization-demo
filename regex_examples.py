# A Python RE cheatsheet based on the documentation for the re module.
import re

def find_match(pattern, p, s):
    '''Search the string s for the re in p.'''
    match = p.search(s)
    if match:
        matched = s[match.start():match.end()]
        print(f"matched:  {repr(pattern)} matches {repr(matched)} in {repr(s)}")
    else:
        print(f"no match: no match for {repr(pattern)} in {repr(s)}")

# Metacharacters.

# .
# (Dot.) In the default mode, this matches any character except a newline. If the DOTALL flag has
# been specified, this matches any character including a newline.

s = "1xx2xx1\n33331"
pattern = "1.*1"  # The Kleene star, meaning 0 or more instances (of . in this case)

# 1 followed by 0 or more of any character except a newline followed by a 1.
p = re.compile(pattern)
find_match(pattern, p, s)

# 1 followed by 0 or more of any character including newlines followed by a 1.
p = re.compile(pattern, flags=re.DOTALL)
find_match(pattern, p, s)

# ^
# (Caret.) Matches the start of the string, and in MULTILINE mode also matches immediately after
# each newline.
print(80 * '-')

s = "a"
pattern = "[0-9]"  # Match "as", but only if they are the beginning of the string.
p = re.compile(pattern)
find_match(pattern, p, s)

s = "1asdf"
pattern = "^(as)"  # Match "as", but only if they are the beginning of the string.
p = re.compile(pattern)
find_match(pattern, p, s)

s = "asdf1"
pattern = "^(as)"  # Match "as", but only if they are the beginning of the string.
p = re.compile(pattern)
find_match(pattern, p, s)

# $
# Matches the end of the string or just before the newline at the end of the string, and in MULTILINE
# mode also matches before a newline. foo matches both ‘foo’ and ‘foobar’, while the regular expression
# foo$ matches only ‘foo’. More interestingly, searching for foo.$ in 'foo1\nfoo2\n' matches ‘foo2’
# normally, but ‘foo1’ in MULTILINE mode; searching for a single $ in 'foo\n' will find two (empty)
# matches: one just before the newline, and one at the end of the string.

print(80 * '-')

s = "asdf1"
pattern = "(as)$"  # Match "as", but only if they are the beginning of the string.
p = re.compile(pattern)
find_match(pattern, p, s)

s = "df1as"
pattern = "(as)$"  # Match "as", but only if they are the beginning of the string.
p = re.compile(pattern)
find_match(pattern, p, s)

# *
# Causes the resulting RE to match 0 or more repetitions of the preceding RE, as many repetitions
# as are possible. ab* will match ‘a’, ‘ab’, or ‘a’ followed by any number of ‘b’s.
#
# +
# Causes the resulting RE to match 1 or more repetitions of the preceding RE. ab+ will match ‘a’
# followed by any non-zero number of ‘b’s; it will not match just ‘a’.
#
# ?
# Causes the resulting RE to match 0 or 1 repetitions of the preceding RE. ab? will match either
# ‘a’ or ‘ab’.

print(80 * '-')

s = "ttttt"
pattern = "a*"  # This will match the empty string.
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "a+"  # This will match one or more consecutive "a".
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "a?"  # This will match zero or one "a".
p = re.compile(pattern)
find_match(pattern, p, s)

# {m}
# Specifies that exactly m copies of the previous RE should be matched; fewer matches cause the entire RE not to
# match. For example, a{6} will match exactly six 'a' characters, but not five.
#
# {m,n}
# Causes the resulting RE to match from m to n repetitions of the preceding RE, attempting to match as many
# repetitions as possible. For example, a{3,5} will match from 3 to 5 'a' characters. Omitting m specifies a
# lower bound of zero, and omitting n specifies an infinite upper bound. As an example, a{4,}b will match
# 'aaaab' or a thousand 'a' characters followed by a 'b', but not 'aaab'. The comma may not be omitted or the
# modifier would be confused with the previously described form.
#

print(80 * '-')

s = "aaaaaa"

pattern = "a{3}"
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "a{42}"
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "a{6,8}"
p = re.compile(pattern)
find_match(pattern, p, s)

# \
# Either escapes special characters (permitting you to match characters like '*', '?', and so forth), or signals
# a special sequence; special sequences are discussed below.
#
# If you’re not using a raw string to express the pattern, remember that Python also uses the backslash as an
# escape sequence in string literals; if the escape sequence isn’t recognized by Python’s parser, the backslash
# and subsequent character are included in the resulting string. However, if Python would recognize the
# resulting sequence, the backslash should be repeated twice. This is complicated and hard to understand, so
# it’s highly recommended that you use raw strings for all but the simplest expressions.

print(80 * '-')

s = r"\n\t\v"  # The r means raw string; the \ are literal and not part of \n, etc.

pattern = r"\\n\\t"  # The RE as a raw string.  We have to escape each \ (as \\) so it is not treated as a
                     # metacharacter when passed to the RE code.
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "\\\\n\\\\t"  # The RE as a regular string.  Python reads the string "\\\\" as representing "\\";
                        # the latter is then passed to the RE code.  Backslashes are a nuisance in REs.
p = re.compile(pattern)
find_match(pattern, p, s)

# []
# Used to indicate a set of characters. In a set:
#
# Characters can be listed individually, e.g. [amk] will match 'a', 'm', or 'k'.
#
# Ranges of characters can be indicated by giving two characters and separating them by a '-', for example [a-z]
# will match any lowercase ASCII letter, [0-5][0-9] will match all the two-digits numbers from 00 to 59, and
# [0-9A-Fa-f] will match any hexadecimal digit. If - is escaped (e.g. [a\-z]) or if it’s placed as the first or
# last character (e.g. [-a] or [a-]), it will match a literal '-'.
#
# Special characters lose their special meaning inside sets. For example, [(+*)] will match any of the literal
# characters '(', '+', '*', or ')'.
#
# Character classes such as \w or \S (defined below) are also accepted inside a set, although the characters
# they match depends on whether ASCII or LOCALE mode is in force.
#
# Characters that are not within a range can be matched by complementing the set. If the first character of the
# set is '^', all the characters that are not in the set will be matched. For example, [^5] will match any
# character except '5', and [^^] will match any character except '^'. ^ has no special meaning if it’s not the
# first character in the set.
#
# To match a literal ']' inside a set, precede it with a backslash, or place it at the beginning of the set. For
# example, both [()[\]{}] and []()[{}] will match a right bracket, as well as left bracket, braces, and
# parentheses.

print(80 * '-')

s = "012345abcde"
pattern = "[0-9]+"
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "[^0-9]+"
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "[a-z]+"
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "[0-9a-z]+"
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "[^0-9a-z]*"
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "[^0-9a-z]+"
p = re.compile(pattern)
find_match(pattern, p, s)

# |
# A|B, where A and B can be arbitrary REs, creates a regular expression that will match either A or B. An
# arbitrary number of REs can be separated by the '|' in this way. This can be used inside groups (see below) as
# well. As the target string is scanned, REs separated by '|' are tried from left to right. When one pattern
# completely matches, that branch is accepted. This means that once A matches, B will not be tested further,
# even if it would produce a longer overall match. In other words, the '|' operator is never greedy. To match a
# literal '|', use \|, or enclose it inside a character class, as in [|].

print(80 * '-')

s = "manbearpig"
pattern = "man | pig"  # The space is significant!
p = re.compile(pattern)
find_match(pattern, p, s)

pattern = "man|pig"  # The space is significant!
p = re.compile(pattern)
find_match(pattern, p, s)

# (...)
# Matches whatever regular expression is inside the parentheses, and indicates the start and end of a group; the
# contents of a group can be retrieved after a match has been performed, and can be matched later in the string
# with the \number special sequence, described below. To match the literals '(' or ')', use \( or \), or enclose
# them inside a character class: [(], [)].

print(80 * '-')

s = "manbearpig"
pattern = "(man|pig)bear"  # The space is significant!
p = re.compile(pattern)
find_match(pattern, p, s)

# (?=...)
# Matches if ... matches next, but doesn’t consume any of the string. This is called a lookahead assertion. For
# example, Isaac (?=Asimov) will match 'Isaac ' only if it’s followed by 'Asimov'.
#
# (?!...)
# Matches if ... doesn’t match next. This is a negative lookahead assertion. For example, Isaac (?!Asimov) will
# match 'Isaac ' only if it’s not followed by 'Asimov'.

print(80 * '-')

s = "Isaac Asimov"
pattern = "(?=Asimov)(Issac )"  # The space is significant!
p = re.compile(pattern)
find_match(pattern, p, s)

s = "Isaac Newton"
find_match(pattern, p, s)

s = "Isaac Asimov"
pattern = "(Issac )(!=Asimov)"  # The space is significant!
p = re.compile(pattern)
find_match(pattern, p, s)

s = "Isaac Newton"
find_match(pattern, p, s)
