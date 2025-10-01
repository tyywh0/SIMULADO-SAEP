-- Usuário
CREATE TABLE IF NOT EXISTS usuario (
    usuario_id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    usuario_login VARCHAR(80) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    tipo VARCHAR(20) NOT NULL CHECK (tipo IN ('admin','estoquista')),
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Categoria
CREATE TABLE IF NOT EXISTS categoria (
    categoria_id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL UNIQUE
);

-- Local de armazenamento
CREATE TABLE IF NOT EXISTS local_armazenamento (
    local_id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    localizacao VARCHAR(255)
);

-- Produto
CREATE TABLE IF NOT EXISTS produto (
    produto_id SERIAL PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    codigo VARCHAR(50) UNIQUE,
    marca VARCHAR(100),
    modelo_compatibilidade VARCHAR(200),
    unidade_medida VARCHAR(50) NOT NULL,
    quantidade_atual INT NOT NULL DEFAULT 0,
    estoque_minimo INT NOT NULL DEFAULT 0,
    data_validade DATE,
    categoria_id INT REFERENCES categoria(categoria_id) ON DELETE SET NULL ON UPDATE CASCADE,
    local_id INT REFERENCES local_armazenamento(local_id) ON DELETE SET NULL ON UPDATE CASCADE,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Movimentação
CREATE TABLE IF NOT EXISTS movimentacao (
    movimentacao_id SERIAL PRIMARY KEY,
    tipo VARCHAR(10) NOT NULL CHECK (tipo IN ('entrada','saida')),
    quantidade INT NOT NULL,
    data_movimentacao TIMESTAMP NOT NULL,
    responsavel_id INT REFERENCES usuario(usuario_id) ON DELETE SET NULL ON UPDATE CASCADE,
    observacoes TEXT,
    produto_id INT REFERENCES produto(produto_id) ON DELETE CASCADE ON UPDATE CASCADE,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Inserts iniciais (somente se não existirem registros)
INSERT INTO usuario (nome, usuario_login, senha, tipo)
SELECT 'Administrador Sistema', 'admin', 'admin123', 'admin'
WHERE NOT EXISTS (SELECT 1 FROM usuario WHERE usuario_login = 'admin');

INSERT INTO usuario (nome, usuario_login, senha, tipo)
SELECT 'Carlos Silva', 'carlos', 'estoq01', 'estoquista'
WHERE NOT EXISTS (SELECT 1 FROM usuario WHERE usuario_login = 'carlos');

INSERT INTO usuario (nome, usuario_login, senha, tipo)
SELECT 'Maria Souza', 'maria', 'estoq02', 'estoquista'
WHERE NOT EXISTS (SELECT 1 FROM usuario WHERE usuario_login = 'maria');

INSERT INTO categoria (nome)
SELECT 'Filtros'
WHERE NOT EXISTS (SELECT 1 FROM categoria WHERE nome = 'Filtros');

INSERT INTO categoria (nome)
SELECT 'Velas de Ignição'
WHERE NOT EXISTS (SELECT 1 FROM categoria WHERE nome = 'Velas de Ignição');

INSERT INTO categoria (nome)
SELECT 'Lubrificantes'
WHERE NOT EXISTS (SELECT 1 FROM categoria WHERE nome = 'Lubrificantes');

INSERT INTO local_armazenamento (nome, localizacao)
SELECT 'Prateleira A', 'Corredor 1 - Parede Norte'
WHERE NOT EXISTS (SELECT 1 FROM local_armazenamento WHERE nome = 'Prateleira A');

INSERT INTO local_armazenamento (nome, localizacao)
SELECT 'Prateleira B', 'Corredor 2 - Parede Sul'
WHERE NOT EXISTS (SELECT 1 FROM local_armazenamento WHERE nome = 'Prateleira B');

INSERT INTO local_armazenamento (nome, localizacao)
SELECT 'Depósito Externo', 'Galpão 3 - Rua Lateral'
WHERE NOT EXISTS (SELECT 1 FROM local_armazenamento WHERE nome = 'Depósito Externo');

INSERT INTO produto (nome, codigo, marca, modelo_compatibilidade, unidade_medida, quantidade_atual, estoque_minimo, data_validade, categoria_id, local_id)
SELECT 'Filtro de Óleo Ultra', 'FILT-001', 'Bosch', 'Fiat Uno 1.0; Fiat Palio 1.0', 'unidade', 20, 5, '2025-12-31', 1, 1
WHERE NOT EXISTS (SELECT 1 FROM produto WHERE codigo = 'FILT-001');

INSERT INTO produto (nome, codigo, marca, modelo_compatibilidade, unidade_medida, quantidade_atual, estoque_minimo, data_validade, categoria_id, local_id)
SELECT 'Vela de Ignição Standard', 'VELA-100', 'NGK', 'Chevrolet Corsa 1.4; Opel Corsa', 'unidade', 50, 10, NULL, 2, 2
WHERE NOT EXISTS (SELECT 1 FROM produto WHERE codigo = 'VELA-100');

INSERT INTO produto (nome, codigo, marca, modelo_compatibilidade, unidade_medida, quantidade_atual, estoque_minimo, data_validade, categoria_id, local_id)
SELECT 'Óleo de Motor 5W30', 'OLEO-5W30', 'Mobil', 'Universal', 'litro', 100, 20, '2026-01-01', 3, 3
WHERE NOT EXISTS (SELECT 1 FROM produto WHERE codigo = 'OLEO-5W30');

-- Movimentações de exemplo (não protegidas contra duplicação deliberada)
INSERT INTO movimentacao (tipo, quantidade, data_movimentacao, responsavel_id, observacoes, produto_id)
VALUES ('entrada', 20, '2025-09-01 09:30:00', 2, 'Reposição de estoque - chegada do fornecedor', 1)
ON CONFLICT DO NOTHING;

INSERT INTO movimentacao (tipo, quantidade, data_movimentacao, responsavel_id, observacoes, produto_id)
VALUES ('saida', 5, '2025-09-05 14:10:00', 3, 'Venda balcão - pedido #123', 2)
ON CONFLICT DO NOTHING;

INSERT INTO movimentacao (tipo, quantidade, data_movimentacao, responsavel_id, observacoes, produto_id)
VALUES ('saida', 10, '2025-09-10 11:00:00', 2, 'Troca de óleo serviço rápido', 3)
ON CONFLICT DO NOTHING;
