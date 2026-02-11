"""
 _______________________________________________________________________________
/                                                                               \
|-------------------------------G LANG INTERPRETER------------------------------|
|------------------------------g stands for garbage.----------------------------|
\_______________________________________________________________________________/

"""

def search(instructions: list, stop_code: str, pc: int) -> int:
    for i in range(pc):
        if (instructions[i] == stop_code):
            return i
    return pc
 
def ev(stack: list, variables: dict, instructions: list, pc: int) -> int:

    top = stack[len(stack)-1]

    if top == "":
        stack.pop()
    elif instructions[pc][0] == "#":
        stack.pop()
    elif top == "+":
        # 1 2 +;
        stack.pop()
        a = int(stack.pop())
        b = int(stack.pop())
        stack.append(a + b)
    elif top == "-":
        # 1 2 -;
        stack.pop()
        b = int(stack.pop())
        a = int(stack.pop())
        stack.append(a - b)
    elif top == "*":
        # 1 2 *
        stack.pop()
        a = int(stack.pop())
        b = int(stack.pop())
        stack.append(a * b)
    elif top == "/":
        # 2 3 /
        stack.pop()
        b = int(stack.pop())
        a = int(stack.pop())
        stack.append(int(a / b))
    elif top == "==":
        # a b ==;
        stack.pop()
        a = int(stack.pop())
        b = int(stack.pop())
        stack.append(1) if a == b else stack.append(0)
    elif top == "!":
        # ... !
        stack.pop()
        a = int(stack.pop())
        stack.append(1) if a == 0 else stack.append(0)
    elif top == "var":
        # a 5 var;
        stack.pop()
        val = int(stack.pop())
        name = stack.pop()
        variables[name] = val
    elif top == "disp":
        # ...
        # disp;
        stack.pop()
        val = str(stack[len(stack)-1])
        if val[len(val) - 2:] == "\\n":
            print(val[:len(val) - 2])
        else:
            print(val, end="")
    elif top[0] == "$":
        # $a;
        val = variables[top.removeprefix("$")]
        stack.pop()
        stack.append(val)
    elif top == "goto":
        # <condition> G<stop code here> goto;
        stack.pop()
        stop = stack.pop().replace("G", "");
        conditional = stack.pop()
        if conditional != 0:
            return search(instructions, stop, pc)
    elif top == "rem":
        # rem;
        stack.pop()
        if (len(stack) > 0):
            stack.pop()

    return pc

f = open("SimpleLang/program.txt")

instructions = f.read().replace('\n', '').split(';')

print(f"instructions = {instructions}")

stack = []
variables = {}

loop_max = len(instructions)
pc = 0
while pc < loop_max:
    toks = instructions[pc].split(' ')
    for tok in toks:
        stack.append(tok)

        # print(f"Stack = {stack}")
        # print(f"Stack top = {stack[len(stack)-1]}")

        pc = ev(stack, variables, instructions, pc)
    pc += 1

print(f"End of Program Variables = {variables}")