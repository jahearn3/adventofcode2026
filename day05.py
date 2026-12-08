# Day 5: Rhythmic Factory

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")[0]
# data = ld.load_data(f"input{day}.txt")[0]

buttons = data.split()

# value = 0


def press_button(value, button):
    # print('Button:', button, 'Value:', value)
    content = button.strip('[]')
    if content.isdigit():
        # print('A')
        if value == 0:
            value = int(content)
        else:
            new_value = str(value) + content
            value = int(new_value)
    elif content[0] == '*':
        # print('*A')
        value *= int(content[1:])
    elif content[0] == '/':
        # print('/A')
        value //= int(content[1:])
    elif len(content) > 2 and content[1:3] == '->':
        # print('A->B')
        a, b = content.split('->')
        new_value = ''
        for c in str(value):
            if c == a:
                new_value += b
            else:
                new_value += c
        value = int(new_value)
    elif content == 'oct':
        # print('oct')
        value = int(oct(value)[2:])
    elif content == 'bksp':
        # print('bksp')
        if len(str(value)) == 1:
            value = 0
        else:
            new_value = ''
            for c in range(len(str(value)) - 1):
                new_value += value[c]
            value = int(new_value)
    else:
        print('Error:', content)
    # print('value:', value)
    return value


resulting_numbers = set()
# i = number of button pushes
for i in range(4):
    n = 0
    value = 0
    if i == 0:
        resulting_numbers.add(value)
    elif i == 1:
        for button in buttons:
            value = 0
            value = press_button(value, button)
            resulting_numbers.add(value)
    elif i == 2:
        for button in buttons:
            value = 0
            value = press_button(value, button)
            for button2 in buttons:
                value = press_button(value, button)
                resulting_numbers.add(value)
    elif i == 3:
        for button in buttons:
            value = 0
            value = press_button(value, button)
            for button2 in buttons:
                value = press_button(value, button)
                for button3 in buttons:
                    value = press_button(value, button)
                    resulting_numbers.add(value)

print(resulting_numbers)
print(sum(resulting_numbers))
