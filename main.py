from services.fabrica import criar_notificacoes
from services.gerenciador import GerenciadorNotificacoes
from services.historico import HistoricoEnvios

notificacoes = criar_notificacoes()

gerenciador = GerenciadorNotificacoes()
mensagem = "Sua aula começa em 10 minutos!"
enviadas = gerenciador.enviar_para_todos(notificacoes, mensagem, urgente=True)

historico = HistoricoEnvios()
historico.registrar(mensagem, enviadas)
