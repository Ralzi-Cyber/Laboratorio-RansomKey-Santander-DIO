# Laboratório de Keylogging — Estudo e Análise Defensiva

> Projeto educacional realizado em ambiente controlado para estudar conceitos associados a monitoramento de teclado, execução de processos Python no Windows, armazenamento local e comunicação SMTP. **Este repositório contém somente documentação e dados sintéticos.**

## Objetivos

- Entender, em nível conceitual, como um keylogger pode coletar eventos de teclado.
- Diferenciar a execução de scripts `.py` e `.pyw` no Windows.
- Identificar riscos de armazenamento de dados digitados em arquivos de texto.
- Reconhecer por que o envio periódico de dados por SMTP pode representar exfiltração.
- Praticar análise de evidências sem publicar código de captura, credenciais ou dados pessoais.

## Estrutura

```text
laboratorio-keylogging-seguro/
├── README.md
├── .gitignore
├── SECURITY.md
├── docs/
│   └── analise-tecnica.md
├── samples/
│   └── eventos_ficticios.txt
└── scripts/
    └── analisar_eventos_demo.py
```

## Conceitos estudados

### Python: `.py` e `.pyw`

- `.py`: normalmente é executado com uma janela de console associada, dependendo da configuração do Windows.
- `.pyw`: normalmente é associado ao `pythonw.exe` e não abre uma janela de console.

A extensão `.pyw` não adiciona, por si só, persistência, inicialização automática ou privilégios elevados.

### Captura e armazenamento

Bibliotecas de monitoramento de entrada podem observar eventos de teclado. O armazenamento de tudo o que uma pessoa digita pode expor mensagens, dados pessoais e credenciais. Por esse motivo, este repositório não inclui código que capture conteúdo digitado.

### Comunicação SMTP

O SMTP é um protocolo usado para envio de e-mails. Um programa que transmite periodicamente registros de entrada para um endereço externo pode funcionar como mecanismo de exfiltração. Este projeto não implementa esse comportamento.

## Demonstração segura

O script `scripts/analisar_eventos_demo.py` lê apenas um arquivo de amostra fictício e contabiliza marcadores já presentes nele. Ele não monitora o teclado, não acessa contas de e-mail e não transmite dados.

Execute a partir da pasta do projeto:

```bash
python scripts/analisar_eventos_demo.py
```

## Evidências

Capturas de tela originais foram deliberadamente deixadas de fora desta versão pública porque exibiam texto digitado durante os testes e informações de configuração. Para adicionar novas imagens, use capturas refeitas com dados inteiramente fictícios e sem senhas, tokens, endereços ou informações corporativas.

## Boas práticas

- Testar somente em máquinas próprias ou com autorização explícita.
- Utilizar dados fictícios.
- Não armazenar senhas ou conteúdo pessoal.
- Não enviar registros de entrada para terceiros.
- Guardar credenciais em gerenciadores de segredos ou variáveis de ambiente; nunca em arquivos versionados.
- Revogar imediatamente qualquer credencial que tenha sido exposta.

## Escopo e limitações

Este é um projeto didático e defensivo. Não é uma ferramenta de monitoramento, vigilância, captura de credenciais ou administração remota.

## Autor

Projeto de estudo independente — fundamentos de Python e segurança cibernética.
