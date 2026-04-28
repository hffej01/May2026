
uploaded to github


A simple Real-Time Bandwidth Monitor (CLI)
This uses /proc/net/dev (fast, no dependencies).

#!/bin/bash

INTERFACE=${1:-eth0}
INTERVAL=1

get_bytes() {
    cat /proc/net/dev | grep "$INTERFACE" | awk '{print $2, $10}'
}

read RX_PREV TX_PREV <<< $(get_bytes)
sleep $INTERVAL

while true; do
    read RX TX <<< $(get_bytes)

    RX_RATE=$(( (RX - RX_PREV) / INTERVAL ))
    TX_RATE=$(( (TX - TX_PREV) / INTERVAL ))

    RX_PREV=$RX
    TX_PREV=$TX

    clear
    echo "Interface: $INTERFACE"
    echo "Download: $(numfmt --to=iec $RX_RATE)/s"
    echo "Upload  : $(numfmt --to=iec $TX_RATE)/s"

    sleep $INTERVAL


==============================================
Run it:
chmod +x bandwidth.sh
./bandwidth.sh eth0
