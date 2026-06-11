class Attendance:
    def __init__(self, client, attendant, data_hora, duracao_minutos):
        self.client = client
        self.attendant = attendant
        self.data_hora = data_hora
        self.duracao = int(duracao_minutos)
        
    def __str__(self):
        return f"[{self.data_hora}] Atendente: {self.attendant.nome}  -> Cliente: {self.client.nome} ({self.duracao} min)"