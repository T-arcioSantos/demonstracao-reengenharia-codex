const assert = require("node:assert/strict");
const test = require("node:test");

const EstoqueService = require("./estoqueService");
const Produto = require("./produto");

test("cadastro valido", () => {
  const servico = new EstoqueService();
  const produto = new Produto("P001", "Caderno", 12.50, 20);

  servico.cadastrarProduto(produto);

  const produtoCadastrado = servico.obterProduto("P001");
  assert.deepEqual(produtoCadastrado, produto);
});

test("rejeita codigo duplicado", () => {
  const servico = new EstoqueService();
  const produto = new Produto("P001", "Caderno", 12.50, 20);
  const produtoDuplicado = new Produto("P001", "Caneta", 2.50, 30);
  servico.cadastrarProduto(produto);

  assert.throws(
    () => servico.cadastrarProduto(produtoDuplicado),
    /codigo/,
  );
});

test("rejeita nome vazio", () => {
  const servico = new EstoqueService();
  const produto = new Produto("P001", "   ", 12.50, 20);

  assert.throws(
    () => servico.cadastrarProduto(produto),
    /nome/,
  );
});

test("rejeita preco invalido", () => {
  const servico = new EstoqueService();
  const produto = new Produto("P001", "Caderno", 0, 20);

  assert.throws(
    () => servico.cadastrarProduto(produto),
    /preco/,
  );
});

test("rejeita estoque inicial negativo", () => {
  const servico = new EstoqueService();
  const produto = new Produto("P001", "Caderno", 12.50, -1);

  assert.throws(
    () => servico.cadastrarProduto(produto),
    /inicial/,
  );
});

test("entrada valida de unidades", () => {
  const servico = new EstoqueService();
  const produto = new Produto("P001", "Caderno", 12.50, 20);
  servico.cadastrarProduto(produto);

  servico.registrarEntrada("P001", 5);

  assert.equal(servico.obterProduto("P001").quantidade, 25);
});

test("saida valida de unidades", () => {
  const servico = new EstoqueService();
  const produto = new Produto("P001", "Caderno", 12.50, 20);
  servico.cadastrarProduto(produto);

  servico.registrarSaida("P001", 7);

  assert.equal(servico.obterProduto("P001").quantidade, 13);
});

test("rejeita saida superior ao estoque", () => {
  const servico = new EstoqueService();
  const produto = new Produto("P001", "Caderno", 12.50, 20);
  servico.cadastrarProduto(produto);

  assert.throws(
    () => servico.registrarSaida("P001", 21),
    /estoque disponivel/,
  );
});

test("lista produtos com estoque abaixo do limite", () => {
  const servico = new EstoqueService();
  const produtoBaixo = new Produto("P001", "Caderno", 12.50, 4);
  const produtoNoLimite = new Produto("P002", "Caneta", 2.50, 5);
  const produtoAlto = new Produto("P003", "Mochila", 89.90, 10);
  servico.cadastrarProduto(produtoBaixo);
  servico.cadastrarProduto(produtoNoLimite);
  servico.cadastrarProduto(produtoAlto);

  const resultado = servico.listarProdutosAbaixoDoLimite(5);

  assert.deepEqual(resultado, [produtoBaixo]);
});
