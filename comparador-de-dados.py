
# Exibe a mensagem inicial e solicita os dados do primeiro usuário.
print ("///Bem-vindo ao seu comparativo de DADOS online///")
print ("Para consultar suas informações preencha os valores abaixo:")

nome1 = input("Qual o nome? ")
salario1 = float(input(f"Qual o seu salário, {nome1}? "))
idade1 = int(input("Qual sua idade? "))
sexo1 = input(f"{nome1} qual seu sexo? Considere F/M. ")

print ("Agora insira os dados da segunda pessoa")

#coleta dados do usuário 2.
nome2 = input("Qual o nome? ")
salario2 = float(input(f"Qual o seu salário, {nome2}? "))
idade2 = int(input("Qual sua idade? "))
sexo2 = input(f"{nome2} qual seu sexo? Considere F/M. ")

# ==========================
# Comparação dos dados
# ==========================

print (f"Vamos ao comparativo {nome1} e {nome2}!")

print ("")
print ("Primeiro, vamos a diferença salarial: ")
if salario1 > salario2:
    print (f"O maior salário pertence a {nome1}, com uma diferença de {salario1-salario2:.2f} reais")
elif salario1 == salario2:
    print (f"Vocês tem o exato mesmo salário! Que coincidência!")
else:
    print (f"O maior salário pertence a {nome2}, com uma diferença de {salario2-salario1:.2f} reais")

print ("")
print ("Agora, vamos comparar a idade de vocês...")
if idade1 > idade2:
    print (f"{nome1} é mais velho(a) que você {nome2}! Com uma diferença de {idade1-idade2} anos!")
elif idade1 == idade2:
    print (f"Caramba! {nome1} e {nome2}, vocês tem a mesma idade!")
else:
    print (f"{nome2} é mais velho(a) que você {nome1}! Com uma diferença de {idade2-idade1} anos!")

print ("")
print ("Por fim, sobre o gênero:")
if sexo1 == sexo2:
    print ("Vocês tem o mesmo gênero!")
else:
    print (f"{nome1} é do gênero {sexo1}, já {nome2} é do gênero {sexo2}")
    
print ("")
print ("Este é o fim do comparativo!")