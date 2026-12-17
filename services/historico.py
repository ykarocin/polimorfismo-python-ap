class HistoricoEnvios:
    def __init__(self):
        self.registros: list[tuple[str, int]] = []

    def registrar(self, mensagem: str, quantidade: int) -> None:
        self.registros.append((mensagem, quantidade))
        print(f"[HISTÓRICO] '{mensagem}' enviada para {quantidade} destinatário(s)")
