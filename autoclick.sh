#!/bin/bash
PIDFILE="/tmp/autoclicker.pid"
TIME="10.0"
UNIT="360000"
TOTALTIME=$(awk -v t="$TIME" -v u="$UNIT" 'BEGIN { print t * u }')
TYPE="click -D $TOTALTIME"
BUTTON="0xC0"
script_dir="$(cd -- "$(dirname -- "$(realpath "$0")")" && pwd)"


echo "ydotool $TYPE $BUTTON"

 if [ -f "$PIDFILE" ]; then
     PID=$(cat "$PIDFILE")

     if kill -0 "$PID" 2>/dev/null; then
         kill "$PID"
     fi

     rm "$PIDFILE"
 else
     (
         while true; do
             echo "ydotool $TYPE $BUTTON"
         done
     ) &
     echo $! > "$PIDFILE"
 fi
