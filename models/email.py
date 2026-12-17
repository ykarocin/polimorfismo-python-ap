from models.base import Notificacao


class NotificacaoEmail(Notificacao):
    def __init__(self, destinatario: str):
        self.destinatario = destinatario

    def enviar(self, mensagem: str) -> None:
        print(f"[EMAIL] Para: {self.destinatario} | Mensagem: {mensagem}")
