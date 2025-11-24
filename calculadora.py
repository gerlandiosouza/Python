import soma
import divisao
import subtracao
import multiplicacao

valor1 = int(input("Informe valor 1:"))

valor2 = int(input("Informe valor 2:"))

operacao = input("Escolha a operação (+, -, /, *)")

def calcular (a, b, op):
    if op == "+":
        soma_total=soma.soma(a, b)
        return soma_total
    elif op == "-":
        sub_total = subtracao.subtracao(a, b)
        return sub_total
    elif op =="/":
        div_total = divisao.divisao(a,b)
        return div_total
    elif op =="*":
        mult_total = multiplicacao.multiplicacao(a,b)
        return mult_total
    else: 
        return "Operação errada, escolha uma operação valida2" 




print(f"O valor calculado é: {calcular(valor1, valor2, operacao)}")
      