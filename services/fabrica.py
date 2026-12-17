from models.base import Notificacao
from models.email import NotificacaoEmail
from models.sms import NotificacaoSMS


def criar_notificacoes() -> list[Notificacao]:
    return [
        NotificacaoEmail("joao@exemplo.com"),
        NotificacaoEmail("maria@exemplo.com"),
        NotificacaoSMS("+55 81 99999-0001"),
        NotificacaoSMS("+55 81 99999-0002"),
    ]
