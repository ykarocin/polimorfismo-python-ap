from models.base import Notificacao


class NotificacaoSMS(Notificacao):
    def __init__(self, numero: str):
        self.numero = numero

    def enviar(self, mensagem: str, urgente: bool = False) -> None:
        prefixo = "URGENTE: " if urgente else ""
        print(f"[SMS]   Para: {self.numero} | Mensagem: {prefixo}{mensagem}")
