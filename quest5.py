class Busao:
    def __init__(self, placa, motorista, num_assentos):
        self.placa = placa
        self.motorista = motorista
        self.assentos = [False] * num_assentos

    def __len__(self):
        return len(self.assentos)

    def __getitem__(self, indice):
        if indice < 0 or indice >= len(self.assentos):
            raise IndexError(f"Escolha um valor entre 0 e {len(self.assentos)}")
        return self.assentos[indice]

    def __setitem__(self, indice, valor):
        if indice < 0 or indice >= len(self.assentos):
            raise IndexError(f"Escolha um valor entre 0 e {len(self.assentos)}")
        
        if not isinstance(valor, bool):
            raise TypeError("Valor deve ser booleano (True/False)")
            
        self.assentos[indice] = valor

    def __str__(self):
        totais = len(self.assentos)
        ocupados = self.assentos.count(True)
        livres = totais - ocupados
        
        return 
            print(f"Ônibus (Placa: {self.placa}) - Motorista: {self.nome_motorista}\n")
            print(f"Assentos ocupados: {ocupados}\n")
            print(f"Assentos livres: {livres}")
        

onibus = Onibus("ABC-1234", "João Silva", 10)
onibus = Onibus("ABC-1234", "João Silva", 10)
print(len(onibus))
onibus[0] = True
print(onibus)
