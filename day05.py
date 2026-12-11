# Day 5: Rhythmic Factory

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")[0]
data = ld.load_data(f"input{day}.txt")[0]

buttons = data.split()


def press_button(value, button):
    content = button.strip('[]')
    if content.isdigit():
        if value == 0:
            value = int(content)
        else:
            new_value = str(value) + content
            value = int(new_value)
    elif content[0] == '*':
        value *= int(content[1:])
    elif content[0] == '/':
        value //= int(content[1:])
    elif len(content) > 2 and content[1:3] == '->':
        a, b = content.split('->')
        new_value = ''
        for c in str(value):
            if c == a:
                new_value += b
            else:
                new_value += c
        value = int(new_value)
    elif content == 'oct':
        value = int(oct(value)[2:])
    elif content == 'bksp':
        if len(str(value)) == 1:
            value = 0
        else:
            value = int(str(value)[:-1])
    else:
        print('Error:', content)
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
            value = press_button(0, button)
            resulting_numbers.add(value)
    elif i == 2:
        for button in buttons:
            value1 = press_button(0, button)
            for button2 in buttons:
                value2 = press_button(value1, button2)
                resulting_numbers.add(value2)
    elif i == 3:
        for button in buttons:
            value1 = press_button(0, button)
            for button2 in buttons:
                value2 = press_button(value1, button2)
                for button3 in buttons:
                    value3 = press_button(value2, button3)
                    resulting_numbers.add(value3)

print(sum(resulting_numbers))

# Part 2
reachable = set()
pending = [0]

while pending:
    value = pending.pop()
    if value in reachable:
        continue
    reachable.add(value)
    for button in buttons:
        next_value = press_button(value, button)
        if next_value > 9999:
            next_value = value  # the button has no effect
        pending.append(next_value)

print(sum(reachable))
