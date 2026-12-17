from abc import ABC, abstractmethod


class Notificacao(ABC):
    @abstractmethod
    def enviar(self, mensagem: str, urgente: bool = False) -> None:
        pass
