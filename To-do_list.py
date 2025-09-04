#lista para armazenar as tarefas 
tasks=[]

def mostrar_tarefas():
    if not tasks:
        print("Nenhuma tarefa cadastrada.")
    else:
        for i,tarefa in enumerate(tasks, start=1):
            status = "Feita" if tarefa["done"] else "Não feita"
    print(f"{i}. {tarefa['title']}) -{status}")

def adicionar_tarefa():
    titulo = input("Digite o título da tarefa:")
    tasks.append({"title": titulo, "done": False})
    print("Tarefa adicionada!")

def marcar_concluida():
    mostrar_tarefas()
    num = int(input("Digite o nuero da tarefa para concluir:"))
    if 1<= num <= len(tasks):
        tasks[num-1]["done"] = True
        print("Tarefa adicionada!")

def deletar_tarefa():
    mostrar_tarefas()
    num = int(input("Digite a tarefa para deletar"))
    if 1 <= num <= len(tasks):
        tasks.pop(num-1)
        print("tarefa deletada!")
    else:
        print("Número invalido")

def menu():
    while True:
        print("\n--- Todo List ---")
        print("1. Mostrar tarefas")
        print("2. Adicionar tarefa")
        print("3. Marcar como conluída")
        print("4. Deletar tarefa")
        print("5. Sair")

        opcao = input("Escolha: ")
        if opcao == "1":
            mostrar_tarefas()
        elif opcao == "2":
            adicionar_tarefa()
        elif opcao == "3":
            marcar_concluida()
        elif opcao == "4":
            deletar_tarefa()
        elif opcao == "5":
            break
        else:
            print("opção inválida")
menu()