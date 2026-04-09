# 🏦 AgiBot – ChatBot de Atendimento Bancário

> Projeto Integrador I-A | Fundamentos de Computação  
> Escola Politécnica – PUC Goiás (CEAD) | 2026

---

## 📋 Descrição

O **AgiBot** é um chatbot de atendimento bancário desenvolvido em Python para o Projeto Integrador I-A da PUC Goiás. O programa simula o sistema de autoatendimento do **Banco Agiotagem**, conduzindo o usuário por meio de um diálogo estruturado com opções fechadas — no estilo dos chatbots comerciais disponíveis no mercado.

---

## ✅ Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| 💬 Diálogo inicial | Saudação personalizada e apresentação do assistente virtual |
| 💰 Verificar saldo | Exibe o saldo atual da conta |
| 🔁 Transferência | Valida destinatário, valor e saldo antes de debitar |
| 📥 Depósito | Valida o valor e atualiza o saldo após confirmação |
| 👋 Encerramento | Mensagem de despedida em qualquer ponto de saída |

---

## 🔁 Fluxo de Diálogo

```
[INÍCIO]
    │
    ▼
AgiBot cumprimenta o usuário
    │
    ├── [1] Acessar minha conta  ──────────────────────┐
    └── [2] Falar com atendente humano (redireciona) ──┘
                                                        │
                                                        ▼
                                              MENU PRINCIPAL
                                                        │
                          ┌─────────────────────────────┼──────────────────────────┐
                          │                             │                          │
                          ▼                             ▼                          ▼
               [1] Verificar saldo          [2] Transferência           [3] Depósito
                          │                             │                          │
               Exibe saldo atual            Solicita destinatário     Solicita valor
                          │                e valor                               │
               ┌──────────┴──────────┐      │                        Valida > 0  │
               │                     │      ├── Valida > 0                        │
          [1] Menu             [2] Encerrar ├── Valida saldo               Confirma?
               │                     │      └── Confirma?                  │      │
               ▼                  Despedida      │      │                [Sim]  [Não]
            Menu                               [Sim]  [Não]               │      │
                                                │      │              Credita  Cancela
                                            Debita  Cancela

                                      [4] Encerrar ──▶ Despedida ──▶ [FIM]
```

---

## 🚀 Como executar

**Requisitos:** Python 3.10 ou superior (necessário para o comando `match/case`).

```bash
python banco_agiotagem.py
```

---

## 🧪 Exemplo de sessão

```
ChatBot: Olá! Tudo bem? 😊
ChatBot: Seja bem-vindo(a) ao Banco Agiotagem, o banco que nunca dorme!
ChatBot: Eu sou o AgiBot, seu assistente virtual. Como posso te ajudar hoje?

         [1] Acessar minha conta
         [2] Falar com um atendente humano

Você: 1

ChatBot: Ótimo! Acessando sua conta...
ChatBot: Conta encontrada! Utilize o menu abaixo.

================= Menu de Atendimento =================
    [1] Verificar saldo
    [2] Realizar transferência
    [3] Realizar depósito
    [4] Encerrar atendimento
=======================================================

Você: 3

ChatBot: Ótimo! Vamos realizar um depósito.
ChatBot: Seu saldo atual antes do depósito é: R$ 1.000,00

ChatBot: Qual o valor do depósito?
Você: R$ 500

ChatBot: Confirmar depósito de R$ 500,00?
         [1] Sim, confirmar
         [2] Não, cancelar

Você: 1

ChatBot: ✅ Depósito de R$ 500,00 realizado com sucesso!
ChatBot: Seu novo saldo é: R$ 1.500,00
```

---

## 🗂️ Estrutura do projeto

```
banco_agiotagem.py   ← código-fonte principal
README.md            ← documentação do projeto
```