# Automação para salvar PDFs do Eberick

`salvar_pdf_auto.ahk` preenche sozinho a janela "Salvar Saída de Impressão como"
(Microsoft Print to PDF) com pasta, prefixo e número sequencial.

1. Instale o AutoHotkey v2: https://www.autohotkey.com
2. Edite o topo do `.ahk` (pasta, prefixo) ou use F9/F10 com ele rodando.
3. Execute o arquivo e imprima no Eberick como de costume.

Atalhos: F8 liga/desliga, F9 prefixo, F10 pasta, F11 zera contador, F12 clica em Imprimir, F7 faz o lote inteiro (F8 interrompe).

> Não testado no seu ambiente. Se o título da janela for diferente no seu Windows,
> ajuste as duas linhas `WinExist(...)` em `VerificaDialogo`.

## Usar os nomes das pranchas
Coloque um `nomes.txt` na mesma pasta do `.ahk`, um nome por linha, na ordem
em que vai imprimir. O exemplo incluído tem os nomes da lista do Eberick.
Acabando a lista, o script volta para prefixo + número.

## Fluxo no AltoQi Builder (Eberick)
Prancha aberta -> botão imprimir do painel PRANCHAS -> janela "Impressão"
(Microsoft Print to PDF) -> OK -> janela de salvar. Com `autoOk := true` o script
confirma o OK e preenche a janela de salvar. Se o OK não for o botão padrão da
janela, coloque `autoOk := false` e clique você mesmo no OK.

## Seta para baixo
Depois de salvar cada PDF o script aperta "seta para baixo" no Builder, conforme
a lista `setas` no topo do `.ahk` (pula as pranchas -FOR). Antes de começar, clique
uma vez na prancha PRO-EST-25-VIG na árvore para o foco ficar na lista.
