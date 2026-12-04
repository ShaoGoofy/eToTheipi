#!/bin/bash
PIDFILE="/tmp/autoclicker.pid"
script_dir="$(cd -- "$(dirname -- "$(realpath "$0")")" && pwd)"
TOTALTIME=$(awk -v t="$TIME" -v u="$UNIT" 'BEGIN { print t * u }')
# the values under here can be modified and will be reset back to normal when using the pyui
TIME="0.0"
UNIT="0.001"
TYPE="click -D 0.01"
BUTTON="0xC0"


echo "ydotool $TYPE $BUTTON"

 if [ -f "$PIDFILE" ]; then
     PID=$(cat "$PIDFILE")

     if kill -0 "$PID" 2>/dev/null; then
         kill "$PID"
     fi

     rm "$PIDFILE"
 else
     sleep 0.05
     (
         while sleep $TOTALTIME; do
             ydotool $TYPE $BUTTON
             sleep $TOTALTIME
         done
     ) &
     echo $! > "$PIDFILE"
 fi
