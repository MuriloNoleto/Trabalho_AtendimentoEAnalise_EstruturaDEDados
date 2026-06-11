class Client:
    def __init__(self, client_id, nome, telefone, prioridade):
        self.id = int(client_id)
        self.nome = nome
        self.telefone=telefone
        self.prioridade =int(prioridade)
        
    def __str__(self):
        p_str ="Prioritario" if self.prioridade== 1 else "Normal"
        return f"[ID: {self.id}] {self.nome} - Tel: {self.telefone} ({p_str})"