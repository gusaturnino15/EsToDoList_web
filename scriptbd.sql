-- APAGAR O DATABASE CASO EXISTA
DROP DATABASE IF EXISTS estodolist;

-- CRIAR O NOVO DATABASE
CREATE DATABASE estodolist;

-- COLOCAR O DATABASE EM USO
USE estodolist;

-- CRIANDO A TABELA TAREFA 
CREATE TABLE tarefa(
    idTarefa INT PRIMARY KEY AUTO_INCREMENT,
    nomeTarefa VARCHAR(30) NOT NULL,
    descricao VARCHAR(100),
    categoria VARCHAR(30) NOT NULL,
    dataPrazo DATE NOT NULL,
    prioridade ENUM('ALTA', 'MEDIA', 'BAIXA') NOT NULL,
    statusTarefa ENUM('Pendente', 'Concluída', 'Não realizada') DEFAULT 'Pendente'
);
