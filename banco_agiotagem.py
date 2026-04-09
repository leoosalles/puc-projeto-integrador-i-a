# =============================================
#   Banco Agiotagem – ChatBot de Atendimento
# =============================================

import re

saldo_atual = 1000.00  # Saldo inicial da conta

def dialogo_inicial():
    print("\nChatBot: Olá! Tudo bem? 😊")
    print("ChatBot: Seja bem-vindo(a) ao Banco Agiotagem, o banco que nunca dorme!")
    print("ChatBot: Eu sou o AgiBot, seu assistente virtual. Como posso te ajudar hoje?\n")
    print("         [1] Acessar minha conta")
    print("         [2] Falar com um atendente humano")

    while True:
        try:
            opcao = int(input("\nVocê: "))
            if opcao == 1:
                print("\nChatBot: Ótimo! Acessando sua conta...")
                print("ChatBot: Conta encontrada! Seu nome de usuário é: Cliente Agiotagem.")
                print("ChatBot: Utilize o menu abaixo para realizar suas operações.\n")
                return
            elif opcao == 2:
                print("\nChatBot: Transferindo para um atendente... Tempo de espera estimado: 47 minutos. 😅")
                print("ChatBot: Brincadeira! Por enquanto só tenho eu mesmo. Vamos pelo menu!")
                return
            else:
                print("ChatBot: Não entendi essa opção. Digite 1 ou 2, por favor.")
        except ValueError:
            print("ChatBot: Por favor, digite apenas números.")


def mostrar_menu():
    print("""
================= Menu de Atendimento =================
    [1] Verificar saldo
    [2] Realizar transferência
    [3] Realizar depósito
    [4] Encerrar atendimento
=======================================================
""")


def encerrar_atendimento():
    print("\nChatBot: Foi um prazer te atender! 😊")
    print("ChatBot: Encerrando seu atendimento no Banco Agiotagem.")
    print("ChatBot: Até a próxima! 👋\n")


def formatar_valor(valor):
    """Formata um float para o padrão brasileiro: 1.234,56"""
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def consultar_saldo():
    global saldo_atual
    print(f"\nChatBot: Seu saldo atual é: R$ {formatar_valor(saldo_atual)}")

    while True:
        print("\nChatBot: O que deseja fazer agora?")
        print("         [1] Retornar ao menu principal")
        print("         [2] Encerrar atendimento")
        try:
            opcao = int(input("\nVocê: "))
            if opcao == 1:
                return
            elif opcao == 2:
                return "encerrar"
            else:
                print("ChatBot: Opção inválida. Digite 1 ou 2.")
        except ValueError:
            print("ChatBot: Digite apenas números, por favor.")


def realizar_transferencia():
    global saldo_atual
    print("\nChatBot: Certo! Vamos realizar uma transferência.")
    print(f"ChatBot: Seu saldo disponível é: R$ {formatar_valor(saldo_atual)}")

    while True:
        try:
            destinatario = input("\nChatBot: Para quem deseja transferir?\nVocê: ").strip()
            if not destinatario:
                print("ChatBot: O nome do destinatário não pode estar vazio.")
                continue

            if not re.match(r"^[A-Za-zÀ-ÖØ-öø-ÿ\s'\-]+$", destinatario):
                print("ChatBot: Nome inválido. Use apenas letras, espaços, hífens ou apóstrofos.")
                continue

            break
        except Exception:
            print("ChatBot: Ocorreu um erro. Tente novamente.")

    while True:
        try:
            valor_str = input(f"\nChatBot: Qual o valor da transferência para {destinatario}?\nVocê: R$ ")
            valor = float(valor_str.replace(",", "."))

            if valor <= 0:
                print("ChatBot: O valor da transferência deve ser maior que zero.")
                continue

            if valor > saldo_atual:
                print(f"ChatBot: Saldo insuficiente! Seu saldo atual é R$ {formatar_valor(saldo_atual)}.")
                print("ChatBot: Deseja informar outro valor?")
                print("         [1] Sim")
                print("         [2] Não, voltar ao menu")
                try:
                    decisao = int(input("\nVocê: "))
                    if decisao == 2:
                        return
                    continue
                except ValueError:
                    continue

            print(f"\nChatBot: Confirmar transferência de R$ {formatar_valor(valor)} para {destinatario}?")
            print("         [1] Sim, confirmar")
            print("         [2] Não, cancelar")

            try:
                confirmacao = int(input("\nVocê: "))
                if confirmacao == 1:
                    saldo_atual -= valor
                    print(f"\nChatBot: ✅ Transferência de R$ {formatar_valor(valor)} realizada com sucesso para {destinatario}!")
                    print(f"ChatBot: Seu novo saldo é: R$ {formatar_valor(saldo_atual)}")
                elif confirmacao == 2:
                    print("\nChatBot: Transferência cancelada. Voltando ao menu principal.")
                else:
                    print("ChatBot: Opção inválida. Transferência cancelada.")
            except ValueError:
                print("ChatBot: Entrada inválida. Transferência cancelada.")
            return

        except ValueError:
            print("ChatBot: Valor inválido. Use apenas números (ex: 150.00 ou 150,00).")


def realizar_deposito():
    global saldo_atual
    print("\nChatBot: Ótimo! Vamos realizar um depósito.")
    print(f"ChatBot: Seu saldo atual antes do depósito é: R$ {formatar_valor(saldo_atual)}")

    while True:
        try:
            valor_str = input("\nChatBot: Qual o valor do depósito?\nVocê: R$ ")
            valor = float(valor_str.replace(",", "."))

            if valor <= 0:
                print("ChatBot: O valor do depósito deve ser maior que zero.")
                continue

            print(f"\nChatBot: Confirmar depósito de R$ {formatar_valor(valor)}?")
            print("         [1] Sim, confirmar")
            print("         [2] Não, cancelar")

            try:
                confirmacao = int(input("\nVocê: "))
                if confirmacao == 1:
                    saldo_atual += valor
                    print(f"\nChatBot: ✅ Depósito de R$ {formatar_valor(valor)} realizado com sucesso!")
                    print(f"ChatBot: Seu novo saldo é: R$ {formatar_valor(saldo_atual)}")
                elif confirmacao == 2:
                    print("\nChatBot: Depósito cancelado. Voltando ao menu principal.")
                else:
                    print("ChatBot: Opção inválida. Depósito cancelado.")
            except ValueError:
                print("ChatBot: Entrada inválida. Depósito cancelado.")
            return

        except ValueError:
            print("ChatBot: Valor inválido. Use apenas números (ex: 200.00 ou 200,00).")


# =============================================
#              Programa Principal
# =============================================

dialogo_inicial()

opcao = 0
while opcao != 4:
    mostrar_menu()
    try:
        opcao = int(input("Você: "))

        if not (1 <= opcao <= 4):
            print("ChatBot: Opção inválida. Por favor, escolha entre 1 e 4.")
            continue

        match opcao:
            case 1:
                resultado = consultar_saldo()
                if resultado == "encerrar":
                    encerrar_atendimento()
                    opcao = 4
            case 2:
                realizar_transferencia()
            case 3:
                realizar_deposito()
            case 4:
                encerrar_atendimento()

    except ValueError:
        print("ChatBot: Entrada inválida. Por favor, digite apenas números.")