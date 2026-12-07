from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule

console = Console()
console.print(Rule("[bold cyan]STAGE 1: SETUP[/bold cyan]"))
console.print(Panel("[bold yellow]CALCULATOR[/bold yellow]", expand=False))


def calculator():
    if op== "+" :
        print(num1+num2)
    elif op == "-":
        print(num1 - num2)
    elif op == "*":
        print(num1*num2)
    elif op == "/":
        print(num1 / num2)
    else:
        print("please enter a real operation ")   

    
num1=float(input("enter the first number :"))
op = input("sellect the operation :")
num2 = float(input("enter the second number :"))

print(calculator())