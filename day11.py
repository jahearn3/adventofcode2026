# Day 11: Sprawling Warehouse

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
data = ld.load_data(f"input{day}.txt")

acc = 2026


def update_acc(acc, equation):
    ft, op, st = equation.split(' ')
    if ft == 'acc':
        acc += int(st)
    elif st == 'acc':
        acc = int(ft) - acc
    return acc


for line in data:
    eq = line.split(' = ')[1]
    if 'if' in eq:
        operation, condition = eq.split(' if ')
        lhs, relation, rhs = condition.split(' ')
        if ((relation == '<' and acc < int(rhs))
                or (relation == '>' and acc > int(rhs))):
            acc = update_acc(acc, operation)
    else:
        acc = update_acc(acc, eq)

print(acc)
