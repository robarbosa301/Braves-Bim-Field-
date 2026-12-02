; ============================================================
;  Salvar PDFs do Eberick automaticamente (Microsoft Print to PDF)
;  Requer AutoHotkey v2  ->  https://www.autohotkey.com
;
;  Como usar:
;   1. Execute este arquivo (duplo clique).
;   2. No Eberick, mande imprimir normalmente na impressora
;      "Microsoft Print to PDF". Quando aparecer a janela
;      "Salvar Saída de Impressão como", o script preenche
;      pasta + nome + numeração e confirma sozinho.
;
;  Atalhos:
;   F8  = liga/desliga a automação
;   F9  = muda o prefixo do nome (ex.: Forma_, Armacao_, Laje_)
;   F10 = muda a pasta de destino
;   F11 = zera o contador
;   F12 = clica em Imprimir no painel PRANCHAS (prancha aberta)
;   F7  = LOTE: faz todas as vigas sozinho (F8 interrompe)
; ============================================================
#Requires AutoHotkey v2.0
#SingleInstance Force
Persistent

; ---------- CONFIGURE AQUI ----------
pasta   := "D:\ROG\PROJETOS\Residencial Eddy\PDF_EST_1PAV"   ; pasta de destino
prefixo := "1PAV_V"                      ; início do nome do arquivo
contador := 8                              ; primeiro número (V8)
ultimo := 13                               ; para sozinho depois deste número (0 = sem limite)
digitos := 1                               ; 1 -> V8, V9...; 2 -> 01, 02...
; Depois de salvar cada PDF, quantas vezes apertar SETA PARA BAIXO na árvore
; do painel PRANCHAS para chegar na próxima viga (pulando as -FOR).
; Ordem: V8=25-VIG, V9=26-VIG (pula 28-FOR e 30-FOR), V10=33-VIG, V11=27-VIG, V12=28-VIG, V13=29-VIG
setas := [1, 3, 1, 1, 1, 0]
inicio := contador
; ------------------------------------

; Opcional: arquivo "nomes.txt" ao lado do script, um nome por linha, na ordem
; em que você vai imprimir (ex.: PRO-EST-25-VIG). Se existir, os PDFs saem com
; esses nomes; quando a lista acabar, volta para prefixo + número.
nomes := []
if FileExist(A_ScriptDir "\nomes.txt") {
    for linha in StrSplit(FileRead(A_ScriptDir "\nomes.txt", "UTF-8"), "`n", "`r") {
        linha := Trim(linha)
        if linha != ""
            nomes.Push(linha)
    }
}

autoOk := true   ; true = também confirma a janela "Impressão" do Builder (botão OK)

SetTitleMatchMode 3   ; título exato (a janela "Impressão" não pode confundir com a de salvar)
ativo := true
DirCreate pasta

TituloDialogo := "ahk_class #32770"  ; janela padrão de diálogo do Windows

SetTimer VerificaDialogo, 300
TrayTip "Automação ligada", "Prefixo: " prefixo "  |  Pasta: " pasta, 2

VerificaDialogo() {
    global ativo, pasta, prefixo, contador, digitos, nomes, ultimo, autoOk, setas, inicio
    if !ativo
        return

    ; 1) janela "Impressão" do AltoQi Builder: confirma com OK (Enter)
    if autoOk {
        h := WinExist("Impressão")
        if h {
            WinActivate h
            if WinWaitActive(h,, 2) {
                Send "{Enter}"
                Sleep 600
            }
            return
        }
    }

    ; 2) janela "Salvar Saída de Impressão como" do Windows
    ; título em português ou inglês
    hwnd := WinExist("Salvar Saída de Impressão como ahk_class #32770")
    if !hwnd
        hwnd := WinExist("Save Print Output As ahk_class #32770")
    if !hwnd
        return

    SetTimer VerificaDialogo, 0          ; pausa o monitor durante o preenchimento
    if contador <= nomes.Length
        nome := nomes[contador] ".pdf"
    else
        nome := prefixo Format("{:0" digitos "}", contador) ".pdf"
    caminho := pasta "\" nome

    WinActivate hwnd
    WinWaitActive hwnd,, 3
    try {
        ControlSetText caminho, "Edit1", hwnd
        Sleep 150
        ControlSend "{Enter}", "Edit1", hwnd
    } catch {
        ; plano B: digita direto
        SendText caminho
        Send "{Enter}"
    }

    ; se já existir um arquivo com o mesmo nome, confirma substituir
    Sleep 400
    if WinExist("Confirmar Salvar como ahk_class #32770")
        || WinExist("Confirm Save As ahk_class #32770") {
        Send "s"       ; "Sim" (em inglês, o Enter também funciona)
        Send "{Enter}"
    }

    ; espera o diálogo fechar e avança o contador
    WinWaitClose hwnd,, 5
    ; seta para baixo na lista de pranchas até a próxima viga
    i := contador - inicio + 1
    if i >= 1 && i <= setas.Length && setas[i] > 0 {
        if hb := WinExist("AltoQi Builder") {
            WinActivate hb
            WinWaitActive hb,, 2
            Sleep 300
            Send "{Down " setas[i] "}"
        }
    }
    contador += 1
    if ultimo > 0 && contador > ultimo {
        ativo := false
        TrayTip "Concluído", "Chegou em " ultimo ". Automação desligada (F8 religa).", 2
    }
    SetTimer VerificaDialogo, 300
}

F8:: {
    global ativo
    ativo := !ativo
    TrayTip "Automação " (ativo ? "LIGADA" : "DESLIGADA"), "", 1
}

F9:: {
    global prefixo, contador
    r := InputBox("Novo prefixo do nome (ex.: Forma_, Armacao_):", "Prefixo", "w300 h120", prefixo)
    if r.Result = "OK" {
        prefixo := r.Value
        contador := 1
    }
}

F10:: {
    global pasta
    nova := DirSelect("*" pasta, 3, "Escolha a pasta de destino dos PDFs")
    if nova != ""
        pasta := nova
}

F11:: {
    global contador
    contador := 1
    TrayTip "Contador zerado", "", 1
}

; F12 = clica no botão "Imprimir" do painel PRANCHAS da prancha aberta.
; O resto (OK + nome + salvar) o script faz sozinho.
; A posição do botão é relativa à janela do Builder (medida de uma tela
; maximizada). Se errar o clique, ajuste BTN_X / BTN_Y (0 a 1).
BTN_X := 0.934
BTN_Y := 0.188
ClicaImprimir() {
    global BTN_X, BTN_Y
    h := WinExist("AltoQi Builder")
    if !h {
        TrayTip "Builder não encontrado", "Abra o AltoQi Builder.", 2
        return false
    }
    WinActivate h
    WinWaitActive h,, 2
    CoordMode "Mouse", "Window"
    WinGetPos ,, &w, &hh, h
    Click Round(w * BTN_X), Round(hh * BTN_Y)
    return true
}

F12:: ClicaImprimir()

; F7 = LOTE: faz sozinho todas as vigas, do contador atual até "ultimo".
; Para interromper, aperte F8.
F7:: {
    global ativo, contador, ultimo
    ativo := true
    while ativo && (ultimo = 0 || contador <= ultimo) {
        antes := contador
        if !ClicaImprimir()
            return
        t := A_TickCount
        while contador = antes && ativo && A_TickCount - t < 30000
            Sleep 200
        if contador = antes {
            TrayTip "Lote interrompido", "Não consegui salvar a viga " antes ".", 3
            return
        }
        Sleep 800
    }
}
