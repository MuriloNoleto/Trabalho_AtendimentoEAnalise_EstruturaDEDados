from datetime import datetime
from models.client import Client
from models.attendant import Attendant
from models.attendance import Attendance
from services.linear import Queue, PriorityQueue, Stack, LinkedList

class ClinicalManager:
    def __init__(self):
        self.clientes_cadastrados = []
        self.atendentes_cadastrados = {}
        self.fila_comum = Queue()
        self.fila_prioridade = PriorityQueue()
        self.historico_atendimentos = []
        self.historico_stack = Stack()
        self.clientes_ativos = LinkedList()
        
    def cadastrar_cliente(self, client_id, nome, telefone, prioridade):
        if self.busca_binaria_cliente(client_id) is not None:
            raise ValueError("ID de cliente ja cadastrado.")
        novo= Client(client_id, nome, telefone, prioridade)
        self.clientes_cadastrados.append(novo)
        self.clientes_cadastrados.sort(key=lambda c: c.id)
        return novo
        
    def cadastrar_atendente(self, attendant_id, nome):
        if int(attendant_id) in self.atendentes_cadastrados:
            raise ValueError("ID de atendente ja cadastrado")
        novo=Attendant(attendant_id, nome)
        self.atendentes_cadastrados[int(attendant_id)]= novo
        return novo
        
    def busca_binaria_cliente(self, client_id):
        return self._busca(0, len(self.clientes_cadastrados) - 1, int(client_id))
        
    def _busca(self, inicio, fim, target):
        if inicio > fim:
            return None
        meio = (inicio + fim) //2
        if self.clientes_cadastrados[meio].id == target:
            return self.clientes_cadastrados[meio]
        if self.clientes_cadastrados[meio].id > target:
            return self._busca(inicio, meio - 1, target)
        return self._busca(meio + 1, fim, target)
        
    def entrar_na_fila(self, client_id):
        cli = self.busca_binaria_cliente(client_id)
        if not cli:
            raise ValueError("Cliente nao encontrado")
        if cli.prioridade== 1:
            self.fila_prioridade.enqueue(cli)
        else:
            self.fila_comum.enqueue(cli)
        return cli
        
    def chamar_proximo(self):
        if not self.fila_prioridade.is_empty():
            cli = self.fila_prioridade.dequeue()
        elif not self.fila_comum.is_empty():
            cli = self.fila_comum.dequeue()
        else:
            return None
        self.clientes_ativos.append(cli)
        return cli
        
    def finalizar_atendimento(self, client_id, attendant_id, duracao):
        cli= self.busca_binaria_cliente(client_id)
        at =self.atendentes_cadastrados.get(int(attendant_id))
        if not cli or not at:
            raise ValueError("Dados invalidos")
        removido = self.clientes_ativos.remove_by_id(int(client_id))
        if not removido:
            raise ValueError("Cliente nao esta ativo.")
        atendimento = Attendance(cli, at, datetime.now().strftime("%d/%m/%Y %H:%M:%S"), duracao)
        self.historico_atendimentos.append(atendimento)
        self.historico_stack.push(atendimento)
        return atendimento

    def desfazer_ultimo(self):
        ult= self.historico_stack.pop()
        if not ult:
            return None
        if ult in self.historico_atendimentos:
            self.historico_atendimentos.remove(ult)
        self.clientes_ativos.append(ult.client)
        return ult