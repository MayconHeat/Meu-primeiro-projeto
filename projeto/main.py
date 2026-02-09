alunos = []

def adicionar_aluno():
    nome = input("Digite o nome do aluno: ")
    idade = int(input("Digite a idade do aluno: "))

    while True:
        nota = float(input("Digite a nota do aluno: "))
        if 0 <= nota <= 10:
            break
        print("Nota inválida.")

    alunos.append({
        'nome': nome,
        'idade': idade,
        'nota': nota
    })

    print("Aluno adicionado com sucesso!\n")


def listar_alunos():
    if not alunos:
        print("Sem alunos cadastrados.")
        return

    for aluno in alunos:
        print(
            f"Nome: {aluno['nome']}\n"
            f"Idade: {aluno['idade']}\n"
            f"Nota: {aluno['nota']}\n{'=' * 30}"
        )


def procurar_aluno(nome_do_aluno):
    if len(alunos) == 0:
        print("Sem alunos cadastrados.")
        return

    encontrado = False

    for aluno in alunos:
        if aluno['nome'].strip().lower() == nome_do_aluno.strip().lower():
            print(
                f"Nome: {aluno['nome']}\n"
                f"Idade: {aluno['idade']}\n"
                f"Nota: {aluno['nota']}\n"
            )
            encontrado = True
            break

    if not encontrado:
        print("Esse aluno não foi encontrado.")

def remover_aluno(nome_do_aluno):
    if len(alunos) == 0:
        print("Sem alunos cadastrados.")
        return

    encontrado = False

    for aluno in alunos:
        if aluno['nome'].strip().lower() == nome_do_aluno.strip().lower():
            alunos.remove(aluno)
            print(f"{nome_aluno} deletado com sucesso!")
            encontrado = True
            break

    if not encontrado:
        print("Esse aluno não foi encontrado.")

def media_de_notas():
   if len(alunos) == 0:
        print("Sem alunos cadastrados.")
        return
   soma = 0
   for aluno in alunos:
      soma += aluno['nota']
   media = soma / len(alunos)
   print(f"A media das notas dos alunos é {media:.2f}")

while True:
    opcoes = int(input(
        "\nO que deseja fazer?\n"
        "1. Adicionar aluno\n"
        "2. Listar todos os alunos\n"
        "3. Buscar aluno pelo nome\n"
        "4. Remover aluno\n"
        "5. Mostrar media geral das notas\n"
        "6. Sair\n"
    ))
    match opcoes:
       case 1:
        adicionar_aluno()
       case 2:
        listar_alunos()
       case 3:
        nome_aluno = input("Qual o nome do aluno? ")
        procurar_aluno(nome_aluno)
       case 4:
        nome_aluno = input("Qual aluno deseja remover? ")
        remover_aluno(nome_aluno)

       case 5:
        media_de_notas()
       case 6:
        print("Saindo...")
        break
       case _:
            print("Opção inválida.")