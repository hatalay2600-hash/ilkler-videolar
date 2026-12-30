cd /home/claude/buz; python3 buz.py donma arka/donma.png .85 16 arka
cd /home/claude/toon; python3 halit3d.py /home/claude/buz/ses/h_sz.json /home/claude/buz/hal
cd /home/claude/hesap; for c in kadran elde; do python3 makine.py $c k/$c .62 8 0,200,1; done; for c in acil cep; do python3 makine.py $c k/$c .62 8 0,200,2; done; echo TAMAM
