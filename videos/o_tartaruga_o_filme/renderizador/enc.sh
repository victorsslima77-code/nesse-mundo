# enc.sh cap
c=$1; a=$(ls F/c$c/*.jpg | head -1 | grep -oE 'f[0-9]+' | tail -1 | tr -d f); n=$(ls F/c$c/*.jpg | wc -l); u=$(ls F/c$c/*.jpg | tail -1 | grep -oE 'f[0-9]+' | tail -1 | tr -d f); echo c$c $((10#$a)) $((10#$u)) $n esperado $((10#$u-10#$a+1))
ffmpeg -nostats -v error -y -framerate 30 -start_number $((10#$a)) -i F/c$c/f%05d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v libx264 -preset veryfast -crf 17 -g 60 -threads 1 V$c.mp4 && ls -la V$c.mp4
