//para rodar o joguinho no terminal, rode:
//node tictactoe.js

const prompt = require('prompt-sync')();

let tabuleiro = [" ", " ", " ", " ", " ", " ", " ", " ", " "];
let jogadorAtual = "X";
//enquanto ninguem ganhou, o jogo continua
let alguemGanhou = false;

function printaTabuleiro() {
    console.log(` 
     ${tabuleiro[0]} | ${tabuleiro[1]} | ${tabuleiro[2]}
     ${tabuleiro[3]} | ${tabuleiro[4]} | ${tabuleiro[5]}
     ${tabuleiro[6]} | ${tabuleiro[7]} | ${tabuleiro[8]}   
    `);
}

function fazJogada(posicao) {
    if (tabuleiro[posicao] === " ") {
        tabuleiro[posicao] = jogadorAtual;
    } else {
        console.log("posicao ja ocupada, escolha outra");
        return false;
    }

    if (verificaVitoria()) {
        printaTabuleiro();
        console.log(`Jogador ${jogadorAtual} ganhou!`);
        alguemGanhou = true;
        return true;
    }

    verificaEmpate();

    jogadorAtual = jogadorAtual === "X" ? "O" : "X";

    
    return true
}

function verificaEmpate(posicao) {
    if (tabuleiro.every((posicao) => posicao !== " ")) {
        printaTabuleiro();
        console.log("Deu empate");
        alguemGanhou = true;
        return true;
    } else {
        return false;
    }
}

function verificaVitoria(){
    const condicoesVitoria = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,4,8],
        [2,4,6],
    ];
    
    return condicoesVitoria.some((condicao) => {
        return tabuleiro[condicao[0]] !== " " && tabuleiro[condicao[0]] === tabuleiro[condicao[1]] && tabuleiro[condicao[1]] === tabuleiro[condicao[2]];
    });
}

while (!alguemGanhou){
    printaTabuleiro();

    const posicao = prompt(`Jogador ${jogadorAtual}, faça sua jogada (0-8): `);

    if (posicao >= 0 && posicao <= 8){
        fazJogada(parseInt(posicao));
    }else{
        console.log("Posicao invalida");
    }
}