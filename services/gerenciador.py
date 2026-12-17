from models.base import Notificacao


class GerenciadorNotificacoes:
    def enviar_para_todos(self, notificacoes: list[Notificacao], mensagem: str) -> None:
        print(f"\n--- Disparando notificações: '{mensagem}' ---")
        for notificacao in notificacoes:
            notificacao.enviar(mensagem)
        print("--- Envio concluído ---\n")
