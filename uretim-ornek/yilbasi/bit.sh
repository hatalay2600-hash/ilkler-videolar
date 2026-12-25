# bit.sh slug Ad : render + kapak + mux + kontrol
a=$1; F=/home/claude/$a/$2.mp4; cd /home/claude/$a/video; rm -rf build; npx remotion bundle --log=error --out-dir=build >/dev/null 2>&1; mkdir -p cikti
npx remotion still build Kapak ../kapak.png --log=error --browser-executable=/usr/bin/google-chrome
npx remotion render build Video cikti/video.mp4 --muted --log=error --concurrency=${3:-1} --browser-executable=/usr/bin/google-chrome
ffmpeg -y -v error -i cikti/video.mp4 -i ../mix/mix.m4a -i ../kapak.png -filter_complex "[0:v][2:v]overlay=enable='lt(n,2)'[v]" -map "[v]" -map 1:a -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart $F
SK=$(ls -d /root/.claude/skills/synced/*/animasyon-uret); python3 $SK/scripts/kontrol.py hareket $F | tail -2; python3 $SK/scripts/flas.py $F 2>&1 | tail -1; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 $F; wc -c $F; ffmpeg -v error -y -ss 0.1 -i $F -vf "fps=1.25,scale=200:-1,tile=13x3" -frames:v 1 /tmp/${a}_t.jpg; echo "$a hazir $(date +%T)"
