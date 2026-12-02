# Automação para salvar PDFs do Eberick

`salvar_pdf_auto.ahk` preenche sozinho a janela "Salvar Saída de Impressão como"
(Microsoft Print to PDF) com pasta, prefixo e número sequencial.

1. Instale o AutoHotkey v2: https://www.autohotkey.com
2. Edite o topo do `.ahk` (pasta, prefixo) ou use F9/F10 com ele rodando.
3. Execute o arquivo e imprima no Eberick como de costume.

Atalhos: F8 liga/desliga, F9 prefixo, F10 pasta, F11 zera contador.

> Não testado no seu ambiente. Se o título da janela for diferente no seu Windows,
> ajuste as duas linhas `WinExist(...)` em `VerificaDialogo`.
