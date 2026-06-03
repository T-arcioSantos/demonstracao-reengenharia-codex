from produto import Produto


class EstoqueService:
    def __init__(self) -> None:
        self._produtos: dict[str, Produto] = {}

    def cadastrar_produto(self, produto: Produto) -> None:
        self._validar_produto(produto)

        if produto.codigo in self._produtos:
            raise ValueError("Ja existe produto cadastrado com este codigo.")

        self._produtos[produto.codigo] = produto

    def registrar_entrada(self, codigo: str, quantidade: int) -> None:
        produto = self._buscar_produto(codigo)
        self._validar_quantidade_movimentacao(quantidade)
        produto.quantidade += quantidade

    def registrar_saida(self, codigo: str, quantidade: int) -> None:
        produto = self._buscar_produto(codigo)
        self._validar_quantidade_movimentacao(quantidade)

        if quantidade > produto.quantidade:
            raise ValueError("Quantidade solicitada maior que o estoque disponivel.")

        produto.quantidade -= quantidade

    def listar_produtos_abaixo_do_limite(self, limite: int) -> list[Produto]:
        if limite < 0:
            raise ValueError("O limite de estoque nao pode ser negativo.")

        return [
            produto
            for produto in self._produtos.values()
            if produto.quantidade < limite
        ]

    def obter_produto(self, codigo: str) -> Produto:
        return self._buscar_produto(codigo)

    def _buscar_produto(self, codigo: str) -> Produto:
        if codigo not in self._produtos:
            raise ValueError("Produto nao encontrado.")

        return self._produtos[codigo]

    def _validar_produto(self, produto: Produto) -> None:
        if not produto.nome.strip():
            raise ValueError("O nome do produto nao pode estar vazio.")

        if produto.preco <= 0:
            raise ValueError("O preco do produto deve ser maior que zero.")

        if produto.quantidade < 0:
            raise ValueError("A quantidade inicial nao pode ser negativa.")

    def _validar_quantidade_movimentacao(self, quantidade: int) -> None:
        if quantidade <= 0:
            raise ValueError("A quantidade movimentada deve ser maior que zero.")
