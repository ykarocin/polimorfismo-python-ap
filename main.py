from services.fabrica import criar_notificacoes
from services.gerenciador import GerenciadorNotificacoes

notificacoes = criar_notificacoes()

gerenciador = GerenciadorNotificacoes()
gerenciador.enviar_para_todos(notificacoes, "Sua aula começa em 10 minutos!")
