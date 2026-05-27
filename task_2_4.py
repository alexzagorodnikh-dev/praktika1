def validate_brackets(code: str) -> bool:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    opening = set('([{')
    closing = set(')]}')

    for ch in code:
        if ch in opening:
            stack.append(ch)
        elif ch in closing:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

    return len(stack) == 0


tests = [
    "if (a > 0) { return [1, 2]; }",
    "func({[]})",
    "((()))",
    "([)]",
    "{[}",
    "",
]

for code in tests:
    result = validate_brackets(code)
    print(f"'{code}' => {result}")
