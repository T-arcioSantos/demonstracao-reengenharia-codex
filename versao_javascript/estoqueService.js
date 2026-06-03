class EstoqueService {
  constructor() {
    this.produtos = new Map();
  }

  cadastrarProduto(produto) {
    this.validarProduto(produto);

    if (this.produtos.has(produto.codigo)) {
      throw new Error("Ja existe produto cadastrado com este codigo.");
    }

    this.produtos.set(produto.codigo, produto);
  }

  registrarEntrada(codigo, quantidade) {
    const produto = this.buscarProduto(codigo);
    this.validarQuantidadeMovimentacao(quantidade);
    produto.quantidade += quantidade;
  }

  registrarSaida(codigo, quantidade) {
    const produto = this.buscarProduto(codigo);
    this.validarQuantidadeMovimentacao(quantidade);

    if (quantidade > produto.quantidade) {
      throw new Error("Quantidade solicitada maior que o estoque disponivel.");
    }

    produto.quantidade -= quantidade;
  }

  listarProdutosAbaixoDoLimite(limite) {
    if (limite < 0) {
      throw new Error("O limite de estoque nao pode ser negativo.");
    }

    return Array.from(this.produtos.values()).filter(
      (produto) => produto.quantidade < limite,
    );
  }

  obterProduto(codigo) {
    return this.buscarProduto(codigo);
  }

  buscarProduto(codigo) {
    if (!this.produtos.has(codigo)) {
      throw new Error("Produto nao encontrado.");
    }

    return this.produtos.get(codigo);
  }

  validarProduto(produto) {
    if (!produto.nome.trim()) {
      throw new Error("O nome do produto nao pode estar vazio.");
    }

    if (produto.preco <= 0) {
      throw new Error("O preco do produto deve ser maior que zero.");
    }

    if (produto.quantidade < 0) {
      throw new Error("A quantidade inicial nao pode ser negativa.");
    }
  }

  validarQuantidadeMovimentacao(quantidade) {
    if (quantidade <= 0) {
      throw new Error("A quantidade movimentada deve ser maior que zero.");
    }
  }
}

module.exports = EstoqueService;
