cd /home/claude/buz
for c in serbet kir donma2 su tasi kapi ic kaz duvar golge baba cocuk sevinc mutfak dron soru donma; do [ -f arka/$c.png ] || python3 buz.py $c arka/$c.png .85 16 arka; [ $c = donma ] || python3 buz.py $c on/$c .6 6 on 0,20; done; echo HEPSI
