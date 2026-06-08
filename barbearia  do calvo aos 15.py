from collections import deque

# Sistema simples para controlar a fila e os atendimentos da barbearia.
# Usei deque porque ele funciona bem para fila: o primeiro que entra é o primeiro que sai.
fila = deque()

# Aqui ficam os clientes que já foram atendidos.
# Isso ajuda no relatório e também mostra que os dados não se perdem depois do atendimento.
historico_atendimentos = []

# Controle geral do dia
clientes_atendidos = 0
faturamento_total = 0.0

# Catálogo de serviços da barbearia
servicos = {
    "1": ("Corte", 30.00),
    "2": ("Barba", 20.00),
    "3": ("Sobrancelha", 10.00),
    "4": ("Corte + Barba", 45.00)
}

# Relatório separado por serviço
# Aqui o sistema guarda quantas vezes cada serviço foi feito e quanto rendeu.
relatorio_servicos = {
    "Corte": {"quantidade": 0, "valor": 0.0},
    "Barba": {"quantidade": 0, "valor": 0.0},
    "Sobrancelha": {"quantidade": 0, "valor": 0.0},
    "Corte + Barba": {"quantidade": 0, "valor": 0.0}
}

while True:
    print("\n===== BARBERIA DO CALVO AOS 15 =====")
    print("1 - Cadastrar cliente")
    print("2 - Atender próximo cliente")
    print("3 - Mostrar fila")
    print("4 - Relatório de gestão")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        # O sistema só continua quando o nome for preenchido.
        while True:
            nome = input("Digite o nome do cliente: ").strip()

            if nome:
                break

            print("Nome inválido. Digite o nome do cliente.")

        servicos_cliente = []
        servicos_escolhidos = set()
        total_cliente = 0.0

        print("\nServiços disponíveis:")
        for codigo, dados in servicos.items():
            print(f"{codigo} - {dados[0]} R$ {dados[1]:.2f}")

        # O cliente pode escolher mais de um tipo de serviço.
        while True:
            escolha = input("Digite o serviço desejado ou 0 para finalizar: ").strip()

            if escolha == "0":
                break

            if escolha in servicos:
                nome_servico = servicos[escolha][0]
                preco_servico = servicos[escolha][1]

                # Evita colocar o mesmo serviço repetido sem querer para o mesmo cliente.
                if escolha not in servicos_escolhidos:
                    servicos_cliente.append((nome_servico, preco_servico))
                    servicos_escolhidos.add(escolha)
                    total_cliente += preco_servico
                    print("Serviço adicionado.")
                else:
                    print("Esse serviço já foi escolhido para esse cliente.")
            else:
                print("Opção de serviço inválida.")

        if servicos_cliente:
            cliente = {
                "nome": nome,
                "servicos": servicos_cliente,
                "total": total_cliente
            }

            fila.append(cliente)
            print(f"{nome} foi colocado na fila.")
        else:
            print("Cadastro cancelado. Nenhum serviço foi escolhido.")

    elif opcao == "2":
        if len(fila) > 0:
            # popleft remove o primeiro cliente da fila, respeitando a ordem de chegada.
            cliente = fila.popleft()

            clientes_atendidos += 1
            faturamento_total += cliente["total"]
            historico_atendimentos.append(cliente)

            print("\nCliente chamado para atendimento:")
            print("Nome:", cliente["nome"])

            print("Serviços realizados:")
            for nome_servico, preco_servico in cliente["servicos"]:
                print(f"- {nome_servico}: R$ {preco_servico:.2f}")

                relatorio_servicos[nome_servico]["quantidade"] += 1
                relatorio_servicos[nome_servico]["valor"] += preco_servico

            print(f"Total a pagar: R$ {cliente['total']:.2f}")
        else:
            print("Não há clientes na fila.")

    elif opcao == "3":
        if len(fila) > 0:
            print("\nClientes aguardando:")
            for posicao, cliente in enumerate(fila, start=1):
                print(f"{posicao} - {cliente['nome']}")
        else:
            print("A fila está vazia.")

    elif opcao == "4":
        print("\n===== RELATÓRIO DE GESTÃO =====")
        print("Clientes atendidos:", clientes_atendidos)
        print("Clientes ainda na fila:", len(fila))

        print("\nQuantidade e faturamento por serviço:")
        for servico, dados in relatorio_servicos.items():
            print(f"{servico}: {dados['quantidade']} realizado(s) - R$ {dados['valor']:.2f}")

        print(f"\nFaturamento total: R$ {faturamento_total:.2f}")

        if historico_atendimentos:
            print("\nHistórico de clientes atendidos:")
            for posicao, cliente in enumerate(historico_atendimentos, start=1):
                nomes_servicos = [servico[0] for servico in cliente["servicos"]]
                print(f"{posicao} - {cliente['nome']} | {', '.join(nomes_servicos)} | R$ {cliente['total']:.2f}")
        else:
            print("\nNenhum cliente foi atendido ainda.")

    elif opcao == "5":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida. Tente novamente.")
