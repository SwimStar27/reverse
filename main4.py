# Reverse a string using a stack

# Get user input
text = input("Enter a string: ")

# Create an empty stack
stack = []

# Push each character onto the stack
for char in text:
    stack.append(char)

# Pop characters from the stack to reverse the string
reversed_text = ""
while stack:
    reversed_text += stack.pop()

# Output the result
print("Reversed string:", reversed_text)