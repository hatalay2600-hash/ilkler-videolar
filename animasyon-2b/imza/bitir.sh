# sh bitir.sh <konu> <Dosya_Adi>   (yatay video: YON=yatay sh bitir.sh ...)
cd "$(dirname "$0")"; a=$1; N=$(python3 film_$a.py sure 2>/dev/null | tail -1); M=$((N/2)); python3 film_$a.py film 0 $M $a/p0.mp4 2>/dev/null & python3 film_$a.py film $M $N $a/p1.mp4 2>/dev/null & wait
printf "file p0.mp4\nfile p1.mp4\n" > $a/l.txt; mkdir -p teslim; ffmpeg -nostdin -v error -y -f concat -safe 0 -i $a/l.txt -i $a/son.wav -c:v libx264 -preset medium -crf 19 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart teslim/$2.mp4; ls -la teslim/$2.mp4
