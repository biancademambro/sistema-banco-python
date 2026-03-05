def cadastro_usuario():
    nome = input("Digite o seu nome completo:")
    cpf = input("Digite o seu CPF (APENAS NÚMEROS): ")
    nascimento = input("Digite a sua data de nascimento DD/MM/AAAA: ")

    if len(cpf) != 11:
        print("O seu CPF está incorreto! Retorne e tente novamente ")
        return 'cpf-invalido'
        
    else:
        conta = {
            "nome": nome, 
            "cpf": cpf,
            "data_nascimento": nascimento, 
            "saldo": 0, 
            "historico": []
        }
        return conta

def menu_opcoes():
    print("=== Menu de Opções ===\n")
    print("[1] DEPOSITAR")
    print("[2] SACAR")
    print("[3] VERIFICAR SALDO")
    print("[4] VERIFICAR EXTRATO")
    print("[5] SAIR")
    
def depositar(conta):
    valor = input("Digite o valor a depositar: R$ ")

    if not valor.isdigit():
        print("Valor inválido! Digite apenas números inteiros")
        return
    
    
    valor_int = int(valor)


    if valor_int <= 0:
        print("Valor do depósito deve ser maior que R$ 0")
        return
    
    conta["saldo"] += valor_int
    conta["historico"].append(f"Depósito R$ {valor_int} ")
    print("Depósito realizado com sucesso! ")

def verificar_saldo(conta):
    print(f"Saldo atual R$ {conta["saldo"]}")

def sacar(conta):
    valor = input("Digite o valor do saque: ")

    if not valor.isdigit():
        print("Valor inválido! Digite apenas números inteiros")
        return
    
    valor_int = int(valor)

    if valor_int <= 0 or valor_int > conta["saldo"]:
         print("Digite um valor válido! ")
         return
    
    conta["saldo"] -= valor_int
    conta["historico"].append(f"Saque R$ {valor_int}")
    print(f"Saque de R$ {valor_int} realizado com sucesso! ")

def mostrar_extrato(conta):
    if len(conta["historico"]) <= 0:
        print("Nenhuma movimentação registrada")
    else:
        for registro in conta["historico"]:
            print(registro)