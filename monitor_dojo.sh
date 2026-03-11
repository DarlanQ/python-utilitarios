#!/bin/bash

# Verifica se o processo 'btm' já está em execução
if pgrep -x "btm" > /dev/null; then
    # Se estiver aberto, encerra o processo (fecha a janela)
    pkill -x "btm"
else
    # Se não estiver aberto, lança o btm dentro do Console do GNOME
    # O comando 'kgx' é o novo terminal padrão do Debian 13
    kgx -e btm
fi

