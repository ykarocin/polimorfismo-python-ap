from models.base import Notificacao


class NotificacaoEmail(Notificacao):
    def __init__(self, destinatario: str):
        self.destinatario = destinatario

    def enviar(self, mensagem: str, urgente: bool = False) -> None:
        prefixo = "[URGENTE] " if urgente else ""
        print(f"[EMAIL] Para: {self.destinatario} | Mensagem: {prefixo}{mensagem}")
