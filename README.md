# 🔐 Gerador de Senhas Seguras

Programa de terminal em **Python** que cria senhas aleatórias fortes, gera frases-senha fáceis de lembrar e **avalia a força** de qualquer senha.

Não precisa instalar nada além do Python: usa só módulos que já vêm com ele.

## ✨ O que faz

- **Senha aleatória**: você escolhe o tamanho (4 a 128) e se quer maiúsculas, números e símbolos
- **Evitar caracteres parecidos**: tira `0 O o 1 l I` para não confundir ao digitar
- **Frase-senha**: várias palavras + um número, tipo `lua-trem-cafe-pixel-vela-rio-4821`
- **Avaliador de força**: calcula a "entropia" (em bits) e dá a nota: Fraca, Média, Forte ou Muito forte
- Garante pelo menos um caractere de cada tipo escolhido

## ▶️ Como rodar

1. Instale o [Python 3](https://www.python.org/downloads/) (o programa foi feito para 3.8 ou mais novo).
2. Abra o terminal na pasta do projeto.
3. Rode:

```bash
python gerador_senhas.py
```

(No Linux/Mac pode ser `python3 gerador_senhas.py`.)

Exemplo de uso:

```
========================================
   GERADOR DE SENHAS SEGURAS
========================================
1) Senha aleatória
2) Frase-senha (palavras)
3) Avaliar uma senha que eu já tenho
0) Sair
Escolha: 1
Tamanho da senha? [16]
...
  Sua senha:  F_Ezr+%fY379uK2q
  Força:      Forte (95 bits)
```

## 🧪 Testes

```bash
python test_gerador.py
```

Os testes verificam tamanho, variedade de caracteres, caracteres parecidos, erros e a nota de força.

## 📚 O que você aprende lendo o código

- Por que usar **`secrets`** em vez de `random` quando o assunto é segurança
- **Funções** com parâmetros e valores padrão
- **Listas, laços (`for`, `while`) e condicionais**
- Como **embaralhar uma lista** na mão (algoritmo de Fisher-Yates)
- **Entropia**: `tamanho × log2(alfabeto)` e por que senha longa vence senha "esperta"
- **Tratamento de entrada do usuário** (repetir a pergunta até vir algo válido)
- O que significa `if __name__ == "__main__"`
- **Testes automáticos** com `unittest`

## ⚠️ Aviso

Este é um projeto de estudo. A lista de palavras da frase-senha é pequena (por isso o programa mostra uma nota menor para frases do que para senhas aleatórias de mesmo tamanho). Para as contas importantes, use um gerenciador de senhas e ative a verificação em duas etapas.

## 🛠️ Tecnologias

Python 3 · módulos `secrets`, `string`, `math`, `unittest`

## 💡 Ideias para evoluir

- Copiar a senha para a área de transferência
- Salvar senhas em um arquivo criptografado
- Ler opções pela linha de comando com `argparse`
- Versão com interface gráfica (tkinter) ou web
