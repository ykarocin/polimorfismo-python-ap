from models.base import Notificacao


class NotificacaoSMS(Notificacao):
    def __init__(self, numero: str):
        self.numero = numero

    def enviar(self, mensagem: str) -> None:
        print(f"[SMS]   Para: {self.numero} | Mensagem: {mensagem}")
