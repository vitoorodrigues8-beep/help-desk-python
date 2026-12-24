
import json
import os

ARQUIVO = "chamados.json"


def carregar_chamados():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    return []


def salvar_chamados():
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(chamados, arquivo, ensure_ascii=False, indent=4)


def exibir_menu():
    print("\n===== SISTEMA HELP DESK =====")
    print("Desenvolvido por José Vitor")
    print("1 - Abrir chamado")
    print("2 - Listar chamados")
    print("3 - Resolver chamado")
    print("4 - Sair")


chamados = carregar_chamados()

if chamados:
    proximo_id = max(chamado["id"] for chamado in chamados) + 1
else:
    proximo_id = 1


while True:
    exibir_menu()

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do usuário: ")
        problema = input("Descreva o problema: ")

        print("\nEscolha a prioridade:")
        print("1 - Baixa")
        print("2 - Média")
        print("3 - Alta")

        prioridade_opcao = input("Prioridade: ")

        if prioridade_opcao == "1":
            prioridade = "Baixa"
        elif prioridade_opcao == "2":
            prioridade = "Média"
        elif prioridade_opcao == "3":
            prioridade = "Alta"
        else:
            prioridade = "Média"

        chamado = {
            "id": proximo_id,
            "usuario": nome,
            "problema": problema,
            "prioridade": prioridade,
            "status": "Aberto"
        }

        chamados.append(chamado)
        salvar_chamados()

        print(f"\nChamado #{proximo_id} registrado com sucesso!")
        proximo_id += 1

    elif opcao == "2":
        print("\n===== CHAMADOS REGISTRADOS =====")

        if not chamados:
            print("Nenhum chamado encontrado.")
        else:
            for chamado in chamados:
                print(f"\nNúmero: {chamado['id']}")
                print(f"Usuário: {chamado['usuario']}")
                print(f"Problema: {chamado['problema']}")
                print(f"Prioridade: {chamado['prioridade']}")
                print(f"Status: {chamado['status']}")

    elif opcao == "3":
        numero = input("Digite o número do chamado: ")
        encontrado = False

        for chamado in chamados:
            if str(chamado["id"]) == numero:
                chamado["status"] = "Resolvido"
                salvar_chamados()
                print("\nChamado resolvido com sucesso!")
                encontrado = True
                break

        if not encontrado:
            print("\nChamado não encontrado.")

    elif opcao == "4":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida. Tente novamente.")
