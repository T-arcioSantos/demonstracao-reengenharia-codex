import unittest

from estoque_service import EstoqueService
from produto import Produto


class TestEstoqueService(unittest.TestCase):
    def setUp(self) -> None:
        self.servico = EstoqueService()

    def test_cadastro_valido(self) -> None:
        produto = Produto("P001", "Caderno", 12.50, 20)

        self.servico.cadastrar_produto(produto)

        produto_cadastrado = self.servico.obter_produto("P001")
        self.assertEqual(produto_cadastrado, produto)

    def test_rejeita_codigo_duplicado(self) -> None:
        produto = Produto("P001", "Caderno", 12.50, 20)
        produto_duplicado = Produto("P001", "Caneta", 2.50, 30)
        self.servico.cadastrar_produto(produto)

        with self.assertRaisesRegex(ValueError, "codigo"):
            self.servico.cadastrar_produto(produto_duplicado)

    def test_rejeita_nome_vazio(self) -> None:
        produto = Produto("P001", "   ", 12.50, 20)

        with self.assertRaisesRegex(ValueError, "nome"):
            self.servico.cadastrar_produto(produto)

    def test_rejeita_preco_invalido(self) -> None:
        produto = Produto("P001", "Caderno", 0, 20)

        with self.assertRaisesRegex(ValueError, "preco"):
            self.servico.cadastrar_produto(produto)

    def test_rejeita_estoque_inicial_negativo(self) -> None:
        produto = Produto("P001", "Caderno", 12.50, -1)

        with self.assertRaisesRegex(ValueError, "inicial"):
            self.servico.cadastrar_produto(produto)

    def test_entrada_valida_de_unidades(self) -> None:
        produto = Produto("P001", "Caderno", 12.50, 20)
        self.servico.cadastrar_produto(produto)

        self.servico.registrar_entrada("P001", 5)

        self.assertEqual(self.servico.obter_produto("P001").quantidade, 25)

    def test_saida_valida_de_unidades(self) -> None:
        produto = Produto("P001", "Caderno", 12.50, 20)
        self.servico.cadastrar_produto(produto)

        self.servico.registrar_saida("P001", 7)

        self.assertEqual(self.servico.obter_produto("P001").quantidade, 13)

    def test_rejeita_saida_superior_ao_estoque(self) -> None:
        produto = Produto("P001", "Caderno", 12.50, 20)
        self.servico.cadastrar_produto(produto)

        with self.assertRaisesRegex(ValueError, "estoque disponivel"):
            self.servico.registrar_saida("P001", 21)

    def test_lista_produtos_com_estoque_abaixo_do_limite(self) -> None:
        produto_baixo = Produto("P001", "Caderno", 12.50, 4)
        produto_no_limite = Produto("P002", "Caneta", 2.50, 5)
        produto_alto = Produto("P003", "Mochila", 89.90, 10)
        self.servico.cadastrar_produto(produto_baixo)
        self.servico.cadastrar_produto(produto_no_limite)
        self.servico.cadastrar_produto(produto_alto)

        resultado = self.servico.listar_produtos_abaixo_do_limite(5)

        self.assertEqual(resultado, [produto_baixo])


if __name__ == "__main__":
    unittest.main()
