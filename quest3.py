class Carteira:
    def __init__(self, moeda, saldo):
        self.moeda = moeda
        self.saldo = saldo

    def converte(self, valor_yuan):
        if self.moeda == "CNY":
            return valor_yuan
        elif self.moeda == "USD":
            return valor_yuan * 0.14
        elif self.moeda == "BRL":
            return valor_yuan * 0.85

    def __add__(self, valor_yuan):
        valor_convertido = self.converte(valor_yuan)
        return self.saldo + valor_convertido

    def __sub__(self, valor_yuan):
        valor_convertido = self.converte(valor_yuan)
        return self.saldo - valor_convertido
print('Soma de carteira USD + 50 yuan = ', carteira_usd + 50.0)