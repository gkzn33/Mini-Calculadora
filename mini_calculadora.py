# Exercício — mini calculadora com funções
def somar(n1,n2):
    if op == '+':
        return n1 + n2
    
def subtrair(n1,n2):
    if op == '-':
        return n1 - n2

def dividir(n1,n2):
    if n2 == 0:
        return ("Erro! 0 nao tem divisao")
    elif op == '/':
        return n1 - n2

def multiplicar(n1,n2):
    if op == '*':
        return n1 - n2
    
#r_soma = somar(n1,n2)
#r_divisao = dividir(n1,n2)
#r_subtrair = subtrair(n1,n2)
#r_multiplica = multiplicar(n1,n2)

#print(f"Resultado de: {n1} {op} {n2} = {r_divisao}")
#resultado = multiplicar(n1,n2),dividir(n1,n2),subtrair(n1,n2),somar(n1,n2)
#print(resultado)

print("=== Mini calculadora ===")
n1 = float(input("Digite o primeiro numero: "))
n2 = float(input("Digite o segundo numero: "))
op = str(input("Agora a operação ( +, - , *, / ): "))

if op == "+":
    res = somar(n1,n2)
elif op == "-":
    res = subtrair(n1,n2)
elif op == "/":
    res = dividir(n1,n2)
elif op == "*":
    res = multiplicar(n1,n2)
else:
    res = "Operacao invalida"
print(f"Resultado: {n1} {op} {n2} = {res}")
