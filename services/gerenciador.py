from models.base import Notificacao


class GerenciadorNotificacoes:
    def enviar_para_todos(self, notificacoes: list[Notificacao], mensagem: str, urgente: bool = False) -> int:
        print(f"\n--- Disparando notificações: '{mensagem}' ---")
        for notificacao in notificacoes:
            notificacao.enviar(mensagem, urgente)
        print("--- Envio concluído ---\n")
        return len(notificacoes)
