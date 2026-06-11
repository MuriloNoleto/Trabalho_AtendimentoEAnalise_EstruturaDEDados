class Attendant:
    def __init__(self, attendant_id, nome):
        self.id =int(attendant_id)
        self.nome = nome
        
    def __str__(self):
        return f"[ID: {self.id}] {self.nome}"