import sys
from structures.manager import ClinicalManager
from services.sorting import merge_sort

def main():
    manager =ClinicalManager()

    while True:
        print("\n==GESTAO CLINICA DE ATENDIMENTO ===")
        print("1. Cadastrar Cliente")
        print("2. Cadastrar Atendente")
        print("3. Inserir Cliente na Fila")
        print("4. Chamar Proximo da fila")
        print("5. Finalizar Atendimento")
        print("6. Desfazer Ultima Finalizacao")
        print("7. Buscar Cliente por ID")
        print("8. Listar Atendimentos por Duracao")
        print("0. Sair")
        
        opcao=input("Opcao:")

        if opcao == "1":
            try:
                id_c = int(input("ID do Cliente: "))
                nome = input("Nome: ")
                tel= input("Telefone: ")
                prio = int(input("Prioridade (1 para Sim ou 0 pra Nao): "))
                res=manager.cadastrar_cliente(id_c, nome, tel, prio)
                print(f"Cliente cadastrado: {res}")
            except Exception as e:
                print(f"Erro: {e}")
                
        elif opcao == "2":
            try:
                id_a =int(input("ID do Atendente: "))
                nome = input("Nome do Atendente: ")
                res = manager.cadastrar_atendente(id_a, nome)
                print(f"Atendente cadastrado: {res}")
            except Exception as e:
                print(f"Erro: {e}")
                
        elif opcao == "3":
            try:
                id_c =int(input("ID do Cliente: "))
                res=manager.entrar_na_fila(id_c)
                print(f"Cliente entrou na fila: {res.nome}")
            except Exception as e:
                print(f"Erro: {e}")
                
        elif opcao== "4":
            cli = manager.chamar_proximo()
            if cli:
                print(f" Chamado: {cli.nome}")
            else:
                print("Filas vazias.")
                
        elif opcao == "5":
            try:
                id_c = int(input("ID do Cliente: "))
                id_a = int(input("ID do Atendente: "))
                dur = int(input("Duracao (min): "))
                at= manager.finalizar_atendimento(id_c, id_a, dur)
                print(f"Finalizado: {at}")
            except Exception as e:
                print(f"Erro: {e}")
                
        elif opcao=="6":
            df =manager.desfazer_ultimo()
            if df:
                print(f"Atendimento de {df.client.nome} desfeito.")
            else:
                print(" Nada para desfazer.")
                
        elif opcao == "7":
            try:
                id_c = int(input("Buscar ID: "))
                c = manager.busca_binaria_cliente(id_c)
                if c:
                    print(f" Encontrado: {c}")
                else:
                    print("Nao encontrado")
            except Exception as e:
                print(f"Erro: {e}")
                
        elif opcao == "8":
            ords = merge_sort(manager.historico_atendimentos.copy(), key_func=lambda x: x.duracao)
            if not ords:
                print("Nenhum atendimento registrado")
            for o in ords:
                print(f"Duracao: {o.duracao} min | Cliente: {o.client.nome}")
                
        elif opcao=="0":
            sys.exit(0)

if __name__ == '__main__':
    main()