# Ceasar Chiper Decrypt

Script em Python para **descriptografar textos cifrados com a Cifra de César**.

A Cifra de César é uma das técnicas de criptografia mais antigas: cada letra do texto é "deslocada" um número fixo de posições no alfabeto. Por exemplo, com deslocamento 3, `A` vira `D`, `B` vira `E`, e assim por diante. Este script faz o caminho inverso e recupera o texto original.

## O que o script faz

- **Descriptografa com um deslocamento conhecido:** se você já sabe a chave (ex.: 3), o script devolve o texto original na hora.
- **Testa todos os 26 deslocamentos possíveis (força bruta):** mostra todas as tentativas de uma vez.
- **Descobre automaticamente o deslocamento mais provável:** usa **análise de frequência com o teste qui-quadrado**, comparando a frequência das letras de cada tentativa com a frequência normal das letras em **inglês**. A tentativa mais parecida com um texto real aparece em primeiro lugar.
- **Preserva maiúsculas, minúsculas, números, espaços e pontuação:** só as letras de A a Z são alteradas.

## Requisitos

- Python 3.6 ou superior
- Nenhuma biblioteca externa é necessária

## Como usar

**Descobrir a chave automaticamente e listar todas as tentativas:**

```bash
python caesar_decrypt.py "Wkh txlfn eurzq ira mxpsv ryhu wkh odcb grj"
```

**Descriptografar com um deslocamento conhecido:**

```bash
python caesar_decrypt.py "Wkh txlfn eurzq ira" -s 3
```

**Ler o texto cifrado de um arquivo:**

```bash
python caesar_decrypt.py -f cifra.txt
```

**Mostrar só as 5 melhores tentativas:**

```bash
python caesar_decrypt.py "Wkh txlfn eurzq ira" --top 5
```

Se você não passar nenhum texto, o script lê da entrada padrão (stdin) ou pede para você digitar o texto cifrado.

## Opções

| Opção | Descrição |
|-------|-----------|
| `texto` | Texto cifrado (opcional se usar `-f` ou stdin) |
| `-f`, `--file` | Lê o texto cifrado de um arquivo |
| `-s`, `--shift` | Deslocamento conhecido (pula a análise) |
| `--top` | Quantas tentativas listar (padrão: 26) |

## Exemplo de saída

```bash
python caesar_decrypt.py "Wkh txlfn eurzq ira mxpsv ryhu wkh odcb grj" --top 3
```

```
[+] Most likely shift: 3 (ROT3)
[+] Plaintext: The quick brown fox jumps over the lazy dog

All candidates (best first):
  shift  3 | score    109.32 | The quick brown fox jumps over the lazy dog
  shift  9 | score    122.94 | Nby kocwe vliqh zir dogjm ipyl nby futs xia
  shift 15 | score    129.18 | Hvs eiwqy pfckb tcl xiadg cjsf hvs zonm rcu
```

Quanto **menor** o `score`, mais a tentativa se parece com um texto em inglês de verdade.

## Observação

A detecção automática funciona melhor com textos em **inglês** e com frases mais longas. Em textos muito curtos ou em outros idiomas, confira a lista de tentativas, porque a resposta certa pode não ser a primeira.
