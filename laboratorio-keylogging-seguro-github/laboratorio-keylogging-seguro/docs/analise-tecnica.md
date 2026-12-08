# Análise técnica do laboratório

## Componentes observados durante o estudo

| Componente | Papel conceitual | Risco associado |
|---|---|---|
| `pynput` | Biblioteca capaz de observar eventos de entrada | Coleta indevida de informações digitadas |
| Arquivo de log | Armazenamento local de eventos | Exposição de mensagens e credenciais |
| Extensão `.pyw` | Execução Python sem console visível em condições usuais | Menor visibilidade para o usuário |
| `smtplib` | Cliente SMTP da biblioteca padrão do Python | Pode ser abusado para transmitir dados |
| `threading.Timer` | Agendamento de uma função após um intervalo | Pode automatizar transmissões recorrentes |

## Observações defensivas

- A ausência de uma janela de console não significa que um processo seja malicioso.
- Investigue processos Python desconhecidos, sua origem, linha de comando, diretório de execução e conexões de rede.
- Verifique arquivos de log inesperados e alterações recentes em diretórios de usuário.
- Monitore conexões de saída incomuns, especialmente processos que não deveriam utilizar SMTP.
- Use proteção de endpoint e políticas de menor privilégio.
- Nunca coloque senhas de aplicativos, tokens ou chaves privadas no código-fonte.

## Limitações da demonstração publicada

O código original de captura e envio não foi incluído. A demonstração pública utiliza somente uma amostra sintética, para permitir o estudo de análise de registros sem coletar dados reais.
