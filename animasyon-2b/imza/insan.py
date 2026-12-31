"""Sifirdan 2B cizgi roman insani. Bas (yaw, ifade, sac), eklemli govde (IK), eller. Birim: boy ~1000, yer y=0."""
from esya import *
from esya import ONL as _ONL,ONLG as _ONLG
KADRO=dict(
 percy=dict(sac='yatik',srenk='#120d14',isik='#4b78b8',ust='onluk',kravat='#c9281e',pant='#3b4358',ten=(TEN,TENG,TENG2)),
 arkadas=dict(sac='kel',srenk='#8a4b22',isik='#d08a4a',biyik=1,gozluk=1,ust='onluk',kravat='#2f7d5b',pant='#5a4a3c',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.16),
 baska=dict(sac='kabarik',srenk='#c98a2e',isik='#ffe08a',ust='yelek',kravat='#2b5fa8',pant='#8a6a45',ten=('#f7c9a2','#dc946c','#b5654a')),
 cocuk=dict(sac='kasket',srenk='#a34a1e',isik='#e08a4a',cil=1,ust='kazak',kravat=None,pant='#4d5b78',ten=('#fbd0ae','#e39c78','#c0705a'),boy=.72,basb=1.18),
 isci=dict(sac='bere',srenk='#2a1c18',isik='#6b5548',sakal=1,ust='tulum',kravat=None,pant='#2f5f8f',ten=('#f2bd94','#d58a62','#ad6047'),sis=1.12),
 isci2=dict(sac='yatik',srenk='#6b3a1c',isik='#c98350',ust='tulum',kravat=None,pant='#a8552a',ten=('#f6c39a','#d98d66','#b5654a')),
 romali=dict(sac='kivir',srenk='#4a2a18',isik='#a8693a',ust='tunik',renk=('#d9643a','#a3401f'),genc=1,pant='#000000',ten=('#f2bd94','#d58a62','#ad6047')),
 romali2=dict(sac='kisa',srenk='#c98a2e',isik='#ffe08a',ust='tunik',renk=('#4f8f5a','#2f6040'),pant='#000000',ten=(TEN,TENG,TENG2)),
 romali3=dict(sac='kel',srenk='#8f8f96',isik='#d8d8de',sakal=1,ust='tunik',renk=('#e0b040','#a87a20'),pant='#000000',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.18),
 fulon=dict(sac='bant',srenk='#1c1218',isik='#5b6b98',sakal=1,ust='tunik',renk=('#8a5a3a','#5c3a22'),pant='#000000',ten=('#f2bd94','#d58a62','#ad6047'),sis=1.10),
 fulon2=dict(sac='kivir',srenk='#a34a1e',isik='#e08a4a',biyik=0,genc=1,ust='tunik',renk=('#5b7f9c','#3a566e'),pant='#000000',ten=('#fbd0ae','#e39c78','#c0705a')),
 vespa=dict(sac='defne',srenk='#c9c4ba',isik='#ffffff',ust='toga',renk=('#8d2a6b','#5f1848'),serit='#f2c14a',pant='#000000',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.16),
 titus=dict(sac='defne',srenk='#5a3218',isik='#b87a45',genc=1,ust='toga',renk=('#fffdf5','#c3cfe0'),serit='#8d2a6b',pant='#000000',ten=(TEN,TENG,TENG2)),
 romalik=dict(sac='topuz',srenk='#2a1a14',isik='#8a5a3a',kadin=1,ust='tunik',uzunluk=1,renk=('#e87a8a','#b04a62'),pant='#000000',ten=('#fbd0b2','#e6a07e','#c4735c')),
 avci=dict(sac='uzun',srenk='#4a2a18',isik='#a8693a',sakal=2,ust='kurk',renk=('#9a6a3e','#6b4526'),pant='#000000',ten=('#f2bd94','#d58a62','#ad6047'),sis=1.12),
 ana=dict(sac='orgu',srenk='#a34a1e',isik='#ef9a52',kadin=1,sade_yuz=1,ust='kurk',uzunluk=1,renk=('#c9a06a','#93703f'),pant='#000000',ten=('#fbd0b2','#e6a07e','#c4735c')),
 oglan=dict(sac='dagin',srenk='#5a3218',isik='#c98350',cil=1,genc=1,ust='kurk',renk=('#7d5a3a','#553a22'),pant='#000000',ten=('#fbd0ae','#e39c78','#c0705a'),boy=.66,basb=1.2),
 dede=dict(sac='uzun',srenk='#b9b4aa',isik='#ffffff',sakal=2,ust='kurk',renk=('#6f6a62','#4a463f'),pant='#000000',ten=('#f9cfae','#e09a78','#bb6e55')),
 vet=dict(sac='topuz',srenk='#c98a2e',isik='#ffe08a',kadin=1,gozluk=1,ust='onluk',kravat='#2f7f86',pant='#3b4358',ten=('#fbd0b2','#e6a07e','#c4735c')),
 kazici=dict(sac='kasket',srenk='#4a2a18',isik='#a8693a',biyik=1,ust='yelek',kravat='#3a3a44',pant='#5a4a3c',ten=('#f2bd94','#d58a62','#ad6047')),
 bugun=dict(sac='dagin',srenk='#2a1a14',isik='#7a5a45',genc=1,ust='kazak',kravat=None,pant='#4d5b78',ten=('#fbd0ae','#e39c78','#c0705a'),boy=.72,basb=1.18),
 uyandiran=dict(sac='topuz',srenk='#a9a49c',isik='#ffffff',sapka='bone',pabuc='#4a2a1c',kadin=1,ust='tunik',uzunluk=1,renk=('#2f7f6a','#1c5546'),pant='#000000',ten=('#fbd0b2','#e6a07e','#c4735c'),sis=.98),
 uykucu=dict(sac='kisa',srenk='#5a3218',isik='#b87a45',sapka='gece',pabuc='#c9462c',biyik=1,ust='tunik',uzunluk=1,renk=('#fffaf0','#c9d3e6'),pant='#000000',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.1),
 huysuz=dict(pabuc='#5b8fd6',sac='kel',srenk='#8f4a22',isik='#d08a4a',sakal=1,ust='tunik',uzunluk=1,renk=('#ffd9d0','#d99a8e'),pant='#000000',ten=('#f6c39a','#d98d66','#b5654a'),sis=1.2),
 genc27=dict(sac='kabarik',srenk='#2a1c18',isik='#7a5a45',genc=1,ust='kazak',kravat=None,pant='#4d5b78',ten=('#fbd0ae','#e39c78','#c0705a')),
 kart1=dict(sac='kivir',srenk='#1c1218',isik='#5b6b98',sakal=1,sapka='migfer',ust='tunik',renk=('#b8322a','#7d1f1a'),pant='#000000',ten=('#f2bd94','#d58a62','#ad6047'),sis=1.08),
 kart2=dict(sac='kisa',srenk='#3a2418',isik='#7a5a45',sapka='migfer',genc=1,ust='tunik',renk=('#e8dcc0','#b5a680'),pant='#000000',ten=('#f6c39a','#d98d66','#b5654a')),
 kart3=dict(sac='kivir',srenk='#4a2a18',isik='#a8693a',biyik=1,sapka='migfer',ust='tunik',renk=('#2f6f8a','#1c4a5e'),pant='#000000',ten=('#f2bd94','#d58a62','#ad6047'),sis=1.12),
 kart4=dict(sac='uzun',srenk='#2a1a14',isik='#7a5a45',sakal=2,ust='kurk',renk=('#9a6a3e','#6b4526'),pant='#000000',ten=('#f2bd94','#d58a62','#ad6047'),sis=1.1),
 hannibal=dict(sac='kivir',srenk='#120d14',isik='#4b5b88',sakal=1,sapka='migfer',ust='tunik',renk=('#7d1f3a','#4f0f22'),pant='#000000',ten=('#f2bd94','#d58a62','#ad6047'),sis=1.14),
 roma1=dict(sac='kisa',srenk='#3a2418',isik='#7a5a45',sapka='migfer',ust='tunik',renk=('#c9281e','#8a1a14'),pant='#000000',ten=('#f6c39a','#d98d66','#b5654a'),sis=1.1),
 roma2=dict(sac='kivir',srenk='#5a3218',isik='#b87a45',biyik=1,sapka='migfer',ust='tunik',renk=('#c9281e','#8a1a14'),pant='#000000',ten=('#f2bd94','#d58a62','#ad6047')),
 dagli=dict(sac='uzun',srenk='#8a4b22',isik='#d08a4a',sakal=2,ust='kurk',renk=('#6f5a3e','#4a3a26'),pant='#000000',ten=('#f6c39a','#d98d66','#b5654a'),sis=1.12),
 bilimci=dict(sac='topuz',srenk='#2a1a14',isik='#8a5a3a',kadin=1,gozluk=1,ust='onluk',kravat='#7d1f3a',pant='#3b4358',ten=('#fbd0b2','#e6a07e','#c4735c')),
 thimo=dict(sac='yatik',srenk='#3a2418',isik='#7a5a45',biyik=1,ust='yelek',kravat='#1c1218',pant='#4a3a2c',ten=('#f6c39a','#d98d66','#b5654a'),sis=1.06),
 howe=dict(sac='kabarik',srenk='#2a1c18',isik='#7a5a45',biyik=1,ust='yelek',kravat='#2b5fa8',pant='#3b4358',ten=('#f2bd94','#d58a62','#ad6047')),
 singer=dict(sac='yatik',srenk='#5a3218',isik='#b87a45',sakal=2,sapka='silindir',ust='yelek',kravat='#c9281e',pant='#1c1820',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.15),
 terzi1=dict(sac='bere',srenk='#2a1c18',isik='#6b5548',sakal=1,ust='tulum',kravat=None,pant='#5a4a3c',ten=('#f2bd94','#d58a62','#ad6047'),sis=1.1),
 terzi2=dict(sac='kel',srenk='#8a4b22',isik='#d08a4a',biyik=1,ust='yelek',kravat='#3a3a44',pant='#5a4a3c',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.16),
 terzi3=dict(sac='kasket',srenk='#4a2a18',isik='#a8693a',ust='kazak',kravat=None,pant='#3b4358',ten=('#f6c39a','#d98d66','#b5654a')),
 dikisci=dict(sac='topuz',srenk='#5a3218',isik='#b87a45',kadin=1,ust='tunik',uzunluk=1,renk=('#4a5a7a','#2f3b52'),pant='#000000',ten=('#fbd0b2','#e6a07e','#c4735c')),
 dikisci2=dict(sac='orgu',srenk='#a34a1e',isik='#ef9a52',kadin=1,ust='tunik',uzunluk=1,renk=('#7d3a4a','#552432'),pant='#000000',ten=('#fbd0b2','#e6a07e','#c4735c')),
 hakim=dict(sac='kel',srenk='#b9b4aa',isik='#ffffff',sakal=1,gozluk=1,ust='tunik',uzunluk=1,renk=('#1c1820','#0e0c12'),pant='#000000',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.15),
 gazali=dict(sac='kisa',srenk='#1a1216',isik='#4a4258',sakal=1,biyik=1,sapka='sarik',taylasan=1,ust='tunik',uzunluk=1,uzunkol=1,cubbe='#efe3c2',kusak='#efe3c2',renk=('#2f4a86','#1d2f5a'),pabuc='#6b3a1c',pant='#2a2440',ten=('#f2bd94','#d58a62','#ad6047'),sis=1.06),
 okcu=dict(sac='kisa',srenk='#5a3218',isik='#b87a45',sapka='bork',biyik=1,ust='tunik',uzunkol=1,kusak='#c9281e',renk=('#d99a2b','#9a6418'),pabuc='#4a2a1c',pant='#5a3a2a',ten=(TEN,TENG,TENG2)),
 jonathan=dict(sac='yatik',srenk='#5a3a24',isik='#b07a4a',genc=1,ust='onluk',renk=('#6b4a34','#432c1e'),kravat='#2b2b3a',pant='#3a3a48',ten=('#fbd0ae','#e39c78','#c0705a')),
 itirazci=dict(sac='kisa',srenk='#7a3a1c',isik='#c97a45',sakal=1,sapka='bork',borkr=('#2f7d5b','#1c5239'),ust='tunik',uzunkol=1,uzunluk=1,kusak='#ffd64a',renk=('#c9462c','#8a2718'),pabuc='#3a2418',pant='#3a2a2a',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.14),
 sarraf=dict(sac='kisa',srenk='#d8d4cc',isik='#ffffff',sakal=1,biyik=1,sapka='sarik',sarikr=('#ffd98a','#d9a84a'),ust='tunik',uzunkol=1,uzunluk=1,cubbe='#fff4e0',kusak='#c9281e',renk=('#2f7f6a','#1c5546'),pabuc='#5a2a1a',pant='#2a3a34',ten=('#f7c9a2','#dc946c','#b5654a'),sis=1.12),
 kalpazan=dict(sac='kisa',srenk='#15101a',isik='#5b5b88',biyik=1,genc=1,sapka='bork',borkr=('#4a3a6a','#2c2244'),ust='tunik',uzunkol=1,kusak='#8a8a98',renk=('#6a5a8a','#453a60'),pabuc='#2a1a18',pant='#2a2436',ten=('#f2bd94','#d58a62','#ad6047'),sis=.94),
 talebe=dict(sac='kisa',srenk='#3a2418',isik='#8a5a38',genc=1,sapka='sarik',ust='tunik',uzunkol=1,uzunluk=1,kusak='#6b3f1f',renk=('#8fb04a','#5f7a2a'),pabuc='#5a3420',pant='#3a3a2a',ten=('#fbd0ae','#e39c78','#c0705a'),sis=.94),
 filozof=dict(sac='uzun',srenk='#c9c4ba',isik='#ffffff',sakal=2,sapka='sarik',sarikr=('#dfe8f4','#9fb0c8'),ust='tunik',uzunkol=1,uzunluk=1,cubbe='#e8dcc0',kusak='#e8dcc0',renk=('#7a3f8a','#50265c'),pabuc='#4a2a1c',pant='#3a2a4a',ten=('#f4c6a2','#d99470','#b0664e')),
 filozof2=dict(sac='kisa',srenk='#2a1c18',isik='#7a5a45',sakal=1,biyik=1,sapka='sarik',sarikr=('#fffaf0','#cfc6b4'),ust='tunik',uzunkol=1,uzunluk=1,cubbe='#f2d9a0',kusak='#f2d9a0',renk=('#a8532a','#6e3216'),pabuc='#4a2a1c',pant='#3a2a2a',ten=(TEN,TENG,TENG2)),
 drakula=dict(sac='yatik',srenk='#e6e6ee',isik='#ffffff',goz='#c9281e',biyik=1,ust='onluk',renk=('#23222e','#12111a'),kravat='#a8182a',pant='#1a1922',ten=('#f1e8e4','#c3b6c4','#8f7f98')),
 drakulag=dict(sac='yatik',srenk='#5d626e',isik='#a4abb8',goz='#e0281e',biyik=1,genc=1,ust='onluk',renk=('#23222e','#12111a'),kravat='#a8182a',pant='#1a1922',ten=('#f6ded4','#d49a98','#a06070'),sis=1.06),
 cingene=dict(sac='kivir',srenk='#1c1218',isik='#5b6b98',biyik=1,ust='yelek',kravat='#c9281e',pant='#4a5a3a',ten=('#f2bd94','#d58a62','#ad6047'),sis=1.1),
 cingene2=dict(sac='kasket',srenk='#6b3a1c',isik='#c98350',sakal=1,ust='tulum',kravat=None,pant='#7a4a2a',ten=('#f7c9a2','#dc946c','#b5654a'),sis=1.16),
 gelin1=dict(sac='dalga',srenk='#d9a83a',isik='#fff0b0',goz='#c9281e',kadin=1,ust='tunik',uzunluk=1,renk=('#e6e2f2','#a49fc4'),kusak='#7a6fa8',pabuc='#7a6fa8',pant='#000000',ten=('#f4ecec','#c9bccc','#94829c')),
 gelin2=dict(sac='dalga',srenk='#1c1420',isik='#5b5b98',goz='#c9281e',kadin=1,ust='tunik',uzunluk=1,renk=('#dcd6ee','#958fba'),kusak='#8a2a4a',pabuc='#7a6fa8',pant='#000000',ten=('#f4ecec','#c9bccc','#94829c')),
 gelin3=dict(sac='topuz',srenk='#5a2c1c',isik='#b06a48',goz='#c9281e',kadin=1,ust='tunik',uzunluk=1,renk=('#ece6e6','#aba0b4'),kusak='#4a5a8a',pabuc='#7a6fa8',pant='#000000',ten=('#f4ecec','#c9bccc','#94829c')),
 # --- ates tasiyanlar (~400 bin yil once; dikissiz post, ciplak ayak) ---
 tasiyan=dict(sac='uzun',srenk='#2e1c14',isik='#8a5a38',sakal=2,ust='kurk',ilkel=1,renk=('#a8703e','#744a26'),pant='#000000',ten=('#f0ba8e','#d08a60','#a86044'),sis=1.12),
 yagmur=dict(sac='dalga',srenk='#6b3418',isik='#d08048',kadin=1,ust='kurk',ilkel=1,uzunluk=1,renk=('#c79a62','#8f6838'),pant='#000000',ten=('#fbd0b2','#e6a07e','#c4735c')),
 atesdede=dict(sac='uzun',srenk='#a9a49c',isik='#ffffff',sakal=2,ust='kurk',ilkel=1,uzunluk=1,renk=('#7d766c','#524c44'),pant='#000000',ten=('#f4c6a2','#d99470','#b0664e')),
 cirak=dict(sac='dagin',srenk='#a8501e',isik='#f0a050',cil=1,genc=1,ust='kurk',ilkel=1,renk=('#b98a50','#7f5a30'),pant='#000000',ten=('#fbd0ae','#e39c78','#c0705a'),boy=.74,basb=1.16),
 neander=dict(sac='dagin',srenk='#a8481c',isik='#f09040',sakal=2,ust='kurk',ilkel=1,renk=('#6f5a48','#4a3a30'),pant='#000000',ten=('#f6c8a0','#d9946a','#b0664a'),sis=1.24),
 neanderk=dict(sac='dalga',srenk='#b8642a',isik='#f4a860',kadin=1,ust='kurk',ilkel=1,uzunluk=1,renk=('#a07a50','#74553a'),pant='#000000',ten=('#fbd0ae','#e39c78','#c0705a')),
 kolyeci=dict(sac='orgu',srenk='#3a1e14',isik='#a86038',kadin=1,ust='kurk',ilkel=1,uzunluk=1,renk=('#d8a860','#a87a3c'),pant='#000000',ten=('#f7c9a0','#dc946c','#b5654a')),
 koylu=dict(sac='kivir',srenk='#2e1c14',isik='#8a5a38',sakal=1,ust='tunik',renk=('#d8b87a','#a8854a'),pant='#000000',ten=('#f0ba8e','#d08a60','#a86044')),
 koylu2=dict(sac='kisa',srenk='#5a3218',isik='#b87a45',biyik=1,ust='tunik',renk=('#b8604a','#8a4030'),pant='#000000',ten=('#f2c096','#d38e64','#ab6246')),
 koylukadin=dict(sac='topuz',srenk='#3a1e14',isik='#a86038',kadin=1,ust='tunik',uzunluk=1,renk=('#c9704a','#9a4c30'),pant='#000000',ten=('#fbd0b2','#e6a07e','#c4735c')),
 koylukadin2=dict(sac='orgu',srenk='#1c1418',isik='#5b6b98',kadin=1,ust='tunik',uzunluk=1,renk=('#5f8fa8','#3f687f'),pant='#000000',ten=('#f7c9a2','#dc946c','#b5654a')),
 koyludede=dict(sac='kel',srenk='#d8d2c8',isik='#ffffff',sakal=2,ust='tunik',uzunluk=1,renk=('#a89a80','#7a6e58'),pant='#000000',ten=('#f4c6a2','#d99470','#b0664e')),
 koyluoglan=dict(sac='dagin',srenk='#5a3218',isik='#c98350',cil=1,genc=1,ust='tunik',renk=('#8fae6a','#648046'),pant='#000000',ten=('#fbd0ae','#e39c78','#c0705a'),boy=.72,basb=1.16),
 ilkusta=dict(sac='kabarik',srenk='#5a2c18',isik='#b8683a',sakal=1,ust='kurk',ilkel=1,renk=('#8f7a5a','#64523a'),pant='#000000',ten=('#f2c096','#d38e64','#ab6246'),sis=1.06),
 siyahsac=dict(sac='dalga',srenk='#1c1418',isik='#5b6b98',kadin=1,ust='kurk',ilkel=1,uzunluk=1,renk=('#8a5a3a','#5c3a22'),pant='#000000',ten=('#f7c9a2','#dc946c','#b5654a')),
 may=dict(ufak=1,sac='orgu',srenk='#d9a03a',isik='#fff0a0',cil=1,genc=1,ust='onluk',palto=('#d9433a','#9a2620'),kravat=None,pant='#e6dccb',pabuc='#4a2a1c',ten=('#fbd0ae','#e39c78','#c0705a'),boy=.60,basb=1.42),
 postaci=dict(sac='kasket',kasket=('#33508a','#223761','#1c2433'),srenk='#5a3218',isik='#b87a45',biyik=1,ust='onluk',palto=('#3f62a8','#29437a'),kravat='#1c2433',pant='#26345a',pabuc='#2a1c18',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.06),
 memur=dict(sac='yatik',srenk='#2a1c18',isik='#7a6a90',gozluk=1,genc=1,ust='yelek',kravat='#29437a',pant='#26345a',pabuc='#2a1c18',ten=(TEN,TENG,TENG2)),
 mudur=dict(sac='kel',srenk='#8f8f96',isik='#d8d8de',biyik=1,gozluk=1,ust='onluk',palto=('#5a4a6b','#3a2f48'),kravat='#c9281e',pant='#2f2838',pabuc='#1c1218',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.2),
 nine=dict(sac='topuz',srenk='#c9c4ba',isik='#ffffff',kadin=1,gozluk=1,ust='onluk',palto=('#8f5fb0','#653f80'),kravat=None,pant='#653f80',pabuc='#4a2a1c',ten=('#fbd0b2','#e6a07e','#c4735c')),
 baba14=dict(sac='kisa',srenk='#7a3f1c',isik='#c98350',ust='yelek',kravat='#3a6a4a',pant='#5a4a3c',ten=('#f6c39a','#d98d66','#b5654a')),
 anne14=dict(sac='topuz',srenk='#7a3a1c',isik='#d98a4a',kadin=1,ust='tunik',uzunluk=1,renk=('#4f9a86','#2f6c5c'),pabuc='#4a2a1c',pant='#000000',ten=('#fbd0b2','#e6a07e','#c4735c')),
 kadin=dict(sac='dalga',srenk='#8a2f1c',isik='#e8794a',kadin=1,ust='kazakk',kravat=None,pant='#2f4a6b',ten=('#fbd0b2','#e6a07e','#c4735c')))
def sac_arka(k,D):
    sr,isk=D['srenk'],D['isik']
    if D['sac']=='uzun': P=[(320,560),(250,720),(280,860),(236,980),(290,1110),(350,1080),(400,1190),(560,1120),(720,1190),(770,1080),(836,1110),(884,980),(840,860),(876,720),(800,560),(560,420)]; k.dol(P,sr); k.cizgi(P,17,kapali=True); [k.cizgi(q,15,.05,.05,c=isk) for q in ([(292,760),(306,900),(284,1000)],[(830,760),(816,900),(840,1000)])]
    if D['sac']=='topuz': [k.c.drawCircle(566,330,q,k.boya(w)) for q,w in((104,k.mur),(92,sr))]; [k.cizgi(q,14,.1,.1,c=isk) for q in ([(500,330),(540,270),(610,268)],[(520,370),(570,320),(630,330)])]
    if D['sac']=='orgu':
        for s_ in(-1,1):
            for i in range(7): x,y=562+s_*(236+10*math.sin(i)),760+i*74; Q=[(x-44,y-20),(x,y-46),(x+44,y-20),(x+30,y+34),(x,y+48),(x-30,y+34)]; k.dol(Q,sr); k.cizgi(Q,12,kapali=True); k.cizgi([(x-20,y-6),(x+4,y-26)],10,.1,.1,c=isk)
            Q=[(x-20,y+44),(x+20,y+44),(x+30,y+110),(x,y+96),(x-30,y+110)]; k.dol(Q,sr); k.cizgi(Q,12,kapali=True); k.cizgi([(x-22,y+46),(x+22,y+46)],20,.8,.8,c='#c9462c')
    if D['sac']=='dalga':
        P=[(330,560),(262,700),(250,860),(276,1010),(262,1120),(330,1180),(430,1160),(690,1160),(800,1186),(868,1110),(846,1000),(872,850),(850,680),(780,540),(560,420)]; k.dol(P,D['srenk']); k.cizgi(P,18,kapali=True); [k.cizgi(q,18,.05,.05,c=D['isik']) for q in ([(300,740),(290,880),(312,1010)],[(826,740),(836,880),(812,1010)],[(330,1090),(350,1140)])]
def bas(k,D,I,yaw=0.):
    "I: kas goz agiz bakis gul kir ter sok; yaw -1..1 (saga +)"
    T,TG,TG2=D['ten']; kd=D.get('kadin'); m=max(.02,I.get('agiz',0)); dj=70*m; sk=I.get('sok',0); kas=I.get('kas',.0); c=k.c; gx=yaw*62; dar=1-.10*abs(yaw)
    f=(lambda x:562+(x-562)*(.95 if x>562 else 1.)*dar) ; ce=.86 if kd else 1.
    Y=[(352,640),(338,740),(348,850),(366,935),(562-164*ce,1010+dj*.3),(562-94*ce,1075+dj*.8),(562+gx*.5,1105+dj),(562+90*ce,1080+dj*.8),(562+160*ce,1010+dj*.3),(752,930),(770,840),(782,740),(772,620),(680,470),(440,470)]; Y=[(f(x)+(gx*.35 if y>850 else gx*.12),y) for x,y in Y]
    for s_,x in((-1,338),(1,778)):
        if s_*yaw>.45: continue
        x=f(x)+gx*.1-s_*0-(yaw*46 if s_*yaw<0 else 0)*-1*.6; E=[(x-s_*6,730),(x+s_*34,712),(x+s_*52,760),(x+s_*40,830),(x+s_*14,880),(x-s_*8,866)]; k.dol(E,T if s_<0 else TG); k.cizgi(E,11,.4,.4); k.cizgi([(x+s_*10,760),(x+s_*32,768),(x+s_*22,815),(x+s_*8,838)],7,.2,.3)
    yp=k.dol(Y,T); k.kes(yp); k.dol([(700+gx*.6,560),(694+gx*.6,700),(724+gx*.6,800),(714+gx*.6,900),(690+gx*.4,985),(640+gx*.4,1040+dj*.8),(585,1080+dj),(560,1140+dj),(860,1130+dj),(860,560)],TG)
    if not k.sade: k.nokta((590,600,790,1180),13,lambda x,y:max(0,min(.40,(x-640-gx*.6)/330)),'#c0553f',.55)
    c.save(); c.translate(gx,0); [k.dol([(q+45,905),(q,880),(q-23,905),(q-3,950),(q+35,950)],'#f4a07c',.7,bul=9) for q in ((395,) if not kd and not D.get('ufak') else (395,690))]; c.restore()
    k.dol([(352,560),(790,560),(790,640),(700,612),(560,640),(430,628),(340,690)],TG,.9)
    if D.get('cil'): [k.c.drawCircle(562+gx+dx,890+dy,6,k.boya(TG2)) for dx,dy in((-120,0),(-96,22),(-140,26),(96,4),(120,24),(140,-2))]
    if D.get('sakal')==2: q=D['srenk']; k.dol([(330,840),(392,900),(440,930),(500,915),(562+gx,925),(630,915),(690,930),(740,900),(800,840),(820,1200+dj),(320,1200+dj)],q)
    elif D.get('sakal'): k.dol([(330,860),(400,930),(470,950),(562+gx,930),(650,950),(730,930),(800,860),(800,1200+dj),(330,1200+dj)],D['srenk'],.92); 
    k.bit(); k.cizgi(Y[0:13],20,.35,.45,.62)
    # burun
    c.save(); c.translate(gx*1.55,0); b=-1 if yaw<-.12 else 1
    if b<0: c.translate(1172,0); c.scale(-1,1)
    if kd: k.cizgi([(596,860),(618,900),(604,926),(584,930)],9,.1,.3); k.dol([(566,926),(580,920),(588,930)],k.mur); k.dol([(600,850),(634,900),(622,930),(600,934)],TG2,.5)
    elif D.get('ufak'): k.dol([(536,900),(562,884),(590,902),(584,926),(542,926)],TG2,.75); k.cizgi([(532,908),(546,930),(580,930),(594,906)],10,.3,.3); k.cizgi([(552,896),(566,892)],6,.2,.2,c='#fff1dc')
    else: k.dol([(600,770),(612,840),(648,888),(652,922),(622,944),(580,950),(600,900),(592,840)],TG2,.85); k.cizgi([(560,790),(556,840),(532,892),(534,924),(558,934)],9,.1,.5); k.cizgi([(604,780),(612,840),(645,885),(648,920),(624,938)],11,.1,.6); k.dol([(548,926),(566,918),(582,932),(566,940)],k.mur); k.dol([(600,934),(618,920),(634,926),(626,940)],k.mur); k.cizgi([(566,868),(576,860),(590,868)],7,.1,.1,c='#fff1dc')
    c.restore()
    # gozler
    g_=I.get('goz',-.6); bx,by=I.get('bakis',(0,.1)); kr=D['srenk'] if D['sac'] not in('yatik',) else '#1c1218'
    for s_,x in((-1,452),(1,672)):
        uz=1-.20*max(0,s_*yaw); c.save(); c.translate(x+gx-s_*max(0,s_*yaw)*14,0); c.scale(uz,1); c.translate(-x,0); y=775; r=(54+10*g_)*(1.26 if D.get('ufak') else 1)
        kx=70*kas; ik=I.get('kizgin',0)*26; K_=[(x-s_*62,668-kx*.55+ik),(x-s_*22,640-kx+ik*.4),(x+s_*34,632-kx-ik*.5),(x+s_*82,672-kx*.65-ik),(x+s_*32,662-kx-ik*.5),(x-s_*20,674-kx+ik*.4),(x-s_*60,700-kx*.5+ik)]
        if kd: K_=[(px,py+6 if i<4 else py-9) for i,(px,py) in enumerate(K_)]
        if I.get('kir') or I.get('mutlu'):
            v=-1 if I.get('mutlu') else 1; k.dol([(x-52,y-20),(x,y-52),(x+52,y-18),(x+50,y+22),(x,y+40),(x-50,y+22)],TG,.6); k.cizgi([(x-54,y+10*v+4),(x-20,y+28*v),(x+22,y+28*v),(x+56,y+8*v+4)],17,.3,.3)
        else:
            G=[(x-r,y+8),(x-r*.62,y-40-20*g_),(x,y-54-26*g_),(x+r*.64,y-38-20*g_),(x+r,y+10),(x+r*.55,y+38+8*g_),(x,y+46+10*g_),(x-r*.55,y+38+8*g_)]
            k.dol([(px+(px-x)*.22,py+(py-y)*.24) for px,py in G],TG,.8); gp=k.dol(G,'#fffdf5'); k.kes(gp); k.dol([(x-r,y-90),(x+r,y-90),(x+r,y-26-20*g_),(x,y-38-24*g_),(x-r,y-22-18*g_)],'#b9c6d4'); ix,iy=x+bx*20,y+by*18; ir=D.get('goz','#3f86a8')
            ub=1.38 if D.get('ufak') else 1; c.drawCircle(ix,iy,27*ub,k.boya(k.mur)); c.drawCircle(ix,iy,21*ub,k.boya(ir)); c.drawCircle(ix,iy,11*ub,k.boya(k.mur)); c.drawCircle(ix-9*ub,iy-11*ub,8*ub,k.boya('#ffffff')); k.bit()
            k.cizgi(G[:5],19 if kd else 16,.25,.35); k.cizgi([G[4],G[5],G[6],G[7],G[0]],6,.2,.2); k.cizgi([(x-r*.7,y+66+8*g_),(x,y+80+8*g_),(x+r*.6,y+68+8*g_)],7,.05,.05) if not kd else [k.cizgi([(x+s_*(r-8-14*i),y-18-13*i-10*g_),(x+s_*(r+20-12*i),y-36-15*i-12*g_)],9,.7,.05) for i in range(3)]
        k.dol(K_,kr); k.cizgi([(x-s_*40,664-kx*.8),(x,650-kx),(x+s_*40,650-kx)],5,.1,.1,c=D['isik'])
        if D.get('gozluk'):
            p=k.boya('#ffffff',.20); c.drawCircle(x,y,82,p); p=k.boya(k.mur); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(13*max(1,k.kal*.8)); c.drawCircle(x,y,82,p); k.cizgi([(x-46,y-34),(x-14,y-58)],10,.2,.2,c='#ffffff')
        c.restore()
    if D.get('gozluk'): k.cizgi([(532+gx,768),(562+gx,756),(592+gx,768)],13,.9,.9); k.cizgi([(372+gx*.9,760),(344,750)],12,.8,.5) if yaw>-.4 else None
    if kas>.5: [k.cizgi([(440+gx,560-18*i),(560+gx,548-20*i),(690+gx,562-18*i)],8,.05,.05) for i in range(2)]
    # agiz
    c.save(); c.translate(gx*1.1,0); gl=I.get('gul',0); ay=992+30*m; aw=(70+18*m)*(.82 if kd else 1); 
    if m<.12:
        k.cizgi([(562-aw,ay-14*gl),(562-aw*.4,ay+8*gl),(562,ay+14*gl),(562+aw*.4,ay+8*gl),(562+aw,ay-20*gl)],13,.2,.3)
        if kd: k.dol([(562-aw*.7,ay-6),(540,ay-20),(562,ay-12),(584,ay-20),(562+aw*.7,ay-8),(584,ay+22),(540,ay+22)],'#c9281e'); k.cizgi([(562-aw*.8,ay-12*gl),(562,ay+4+8*gl),(562+aw*.8,ay-14*gl)],8,.2,.2)
        k.cizgi([(535,ay+36),(562,ay+42),(592,ay+35)],7,.05,.05)
        if gl>.3: [k.cizgi([(562+s_*(aw+6),ay-34*gl),(562+s_*(aw+16),ay-12*gl),(562+s_*(aw+8),ay+8)],8,.1,.1) for s_ in(-1,1)]
    else:
        ah=14+78*m; ku=34*gl; A=[(562-aw*(1+.2*gl),ay-ah*.25-ku),(562-aw*.55,ay-ah*.78+ku*.3),(562,ay-ah*.72+ku*.5),(562+aw*.55,ay-ah*.80+ku*.3),(562+aw*(1+.2*gl),ay-ah*.22-ku),(562+aw*.72,ay+ah*.62),(562,ay+ah),(562-aw*.72,ay+ah*.62)]
        ap=k.dol(A,'#4a0d17'); k.kes(ap); k.dol([(562-aw*1.3,ay-ah-ku),(562+aw*1.3,ay-ah-ku),(562+aw*1.0,ay-ah*.40+ku*.3),(562,ay-ah*.30+ku*.5),(562-aw*1.0,ay-ah*.40+ku*.3)],'#fffdf5'); k.dol([(562-aw*.6,ay+ah*1.1),(562-aw*.45,ay+ah*.40),(562,ay+ah*.28),(562+aw*.45,ay+ah*.40),(562+aw*.6,ay+ah*1.1)],'#e0514e'); k.bit(); k.cizgi(A,14 if not kd else 18,kapali=True,c=None if not kd else '#a81c1c'); k.cizgi([(530,ay+ah+24),(562,ay+ah+32),(600,ay+ah+22)],9,.05,.05)
    if not kd and not D.get('cil') and not D.get('genc'): [k.cizgi([(562+s_*98,905),(562+s_*128,950),(562+s_*126,1010)],10,.1,.1) for s_ in(-1,1)]
    if D.get('biyik'): B=[(562,936),(620,930),(680,958),(716,940),(700,986),(640,998),(562,972),(486,998),(424,986),(408,940),(446,958),(504,930)]; k.dol(B,D['srenk']); k.cizgi(B,11,kapali=True); [k.cizgi(q,7,.05,.05,c=D['isik']) for q in ([(600,950),(650,972),(690,972)],[(524,950),(474,972),(434,972)])]
    c.restore()
    if D.get('sakal')==2:
        SK=[(352,900),(352,1000+dj*.4),(400,1130+dj*.8),(450,1110+dj),(500,1215+dj),(562,1160+dj),(620,1220+dj),(680,1115+dj),(740,1130+dj*.8),(776,1000+dj*.4),(772,900)]; ST=SK+[(700,1010+dj*.9),(640,1062+dj),(562,1076+dj),(484,1062+dj),(424,1010+dj*.9)]; k.dol(ST,D['srenk']); k.cizgi(SK,13,.3,.3); [k.cizgi(q,10,.05,.05,c=D['isik']) for q in ([(400,1030),(420,1080+dj)],[(500,1110+dj),(510,1170+dj)],[(620,1110+dj),(615,1170+dj)],[(710,1040),(700,1090+dj)])]; BB=[(470+gx,962),(520+gx,944),(562+gx,952),(604+gx,944),(654+gx,962),(620+gx,974),(562+gx,966),(504+gx,974)]; k.dol(BB,D['srenk']); k.cizgi(BB,7,kapali=True)
    # sac
    c.save(); c.translate(-gx*.12+0,0); sr,isk=D['srenk'],D['isik']; h=D['sac']
    if h=='yatik':
        SA=[(330,770),(306,650),(318,520),(392,408),(520,352),(655,356),(770,428),(824,545),(816,660),(792,770),(776,690),(762,600),(700,540),(610,528),(520,548),(470,500),(440,560),(384,610),(356,680),(346,760)]; k.dol(SA,sr); k.kes(SA); [k.cizgi(q,w,.05,.05,c=isk) for q,w in (([(470,498),(520,440),(620,408),(730,452)],20),([(500,520),(570,470),(670,456),(758,520)],15),([(448,498),(420,450),(440,420)],13),([(420,560),(378,520),(376,470)],14),([(350,690),(326,660),(320,630)],7),([(800,640),(806,580),(790,530)],9))]; k.bit(); k.cizgi(SA,12,kapali=True)
        for q in ([(470,392),(452,300),(490,236)],[(530,368),(540,278),(604,226)],[(600,364),(650,292),(730,276)],[(400,430),(346,362),(338,292)]):
            u=min(1.2,sk); u>.1 and k.cizgi([q[0]]+[(q[0][0]+(p[0]-q[0][0])*u,q[0][1]+(p[1]-q[0][1])*u) for p in q[1:]],30,1,.02,.05,c=sr)
    elif h=='kel':
        KF=[(346,660),(352,540),(430,430),(560,396),(690,430),(768,540),(776,660),(700,606),(560,590),(420,606)]; k.dol(KF,T); k.kes(KF); k.dol([(690,400),(800,520),(800,680),(716,620),(720,520)],TG); k.bit(); k.cizgi(KF[:7],20,.4,.4); k.cizgi([(450,520),(490,470),(540,452)],16,.1,.1,c='#ffffff'); 
        for s_,x in((-1,338),(1,786)): P=[(x,560),(x+s_*46,640),(x+s_*38,740),(x-s_*4,770),(x-s_*16,680)]; k.dol(P,sr); k.cizgi(P,12,kapali=True); k.cizgi([(x+s_*18,640),(x+s_*22,720)],9,.1,.1,c=isk)
        k.cizgi([(520,400),(500,350),(540,330)],9,.8,.05); k.cizgi([(570,396),(580,340),(620,330)],9,.8,.05)
    elif h=='kabarik':
        SA=[(334,770),(300,640),(320,500),(400,420),(470,330),(560,350),(640,310),(720,370),(790,420),(830,550),(808,690),(790,770),(776,680),(740,590),(650,600),(560,560),(470,610),(390,600),(356,690)]; k.dol(SA,sr); k.kes(SA); [k.cizgi(q,18,.05,.05,c=isk) for q in ([(430,520),(480,420),(560,400)],[(560,510),(620,410),(700,420)],[(690,540),(740,470),(790,500)],[(340,640),(350,540),(400,480)])]; k.bit(); k.cizgi(SA,15,kapali=True)
    elif h=='kasket':
        for q in ([(336,660),(322,760),(350,800),(372,700)],[(784,660),(800,760),(774,800),(756,700)],[(420,600),(450,680),(520,610),(560,670),(620,600)]): k.dol(q,sr); k.cizgi(q,10,kapali=True)
        P=[(300,610),(290,500),(380,392),(560,350),(740,392),(836,500),(826,610),(560,570)]; KR=D.get('kasket',('#8a7a5a','#5f5440','#6f624a')); k.dol(P,KR[0]); k.kes(P); k.dol([(700,340),(860,460),(860,640),(720,600)],KR[1]); [k.cizgi([(560,350),(x,590)],8,.1,.4) for x in(380,500,640,760)]; k.bit(); k.cizgi(P,16,kapali=True); V=[(300,600),(430,560),(640,556),(800,590),(740,660),(520,672),(340,664)]; k.dol(V,KR[2]); k.cizgi(V,15,kapali=True); c.drawCircle(560,352,16,k.boya(k.mur)); D.get('kasket') and (k.dol([(500,440),(620,440),(606,520),(560,540),(514,520)],'#f2c14a'),k.cizgi([(500,440),(620,440),(606,520),(560,540),(514,520)],11,kapali=True))
    elif h=='bere':
        P=[(326,640),(320,520),(400,410),(560,362),(720,410),(800,520),(796,640),(560,600)]; k.dol(P,'#c9462c'); k.kes(P); k.dol([(690,360),(830,480),(830,660),(706,640)],'#8a2718'); [k.cizgi([(x,380),(x+(x-560)*.25,640)],7,.3,.3) for x in range(380,780,50)]; k.bit(); k.cizgi(P,16,kapali=True); V=[(316,590),(560,548),(806,590),(808,668),(560,628),(314,668)]; k.dol(V,'#e0603f'); k.cizgi(V,14,kapali=True)
    elif h in('kivir','bant'):
        r=np.random.default_rng(7); N=[(338,700,46),(326,620,54),(336,540,60),(380,470,66),(450,424,70),(530,398,72),(610,398,72),(690,424,70),(752,480,64),(792,556,58),(800,640,50),(786,710,42),(420,560,50),(490,520,54),(570,508,56),(650,520,54),(716,568,48)]
        [c.drawCircle(x,y,q+7,k.boya(k.mur)) for x,y,q in N]; [c.drawCircle(x,y,q,k.boya(sr)) for x,y,q in N]; [k.cizgi([(x-q*.5,y+q*.05),(x-q*.2,y-q*.45),(x+q*.35,y-q*.4)],10,.1,.1,c=isk) for x,y,q in N]
        if h=='bant': P=[(330,600),(560,556),(800,600),(802,652),(560,612),(328,656)]; k.dol(P,'#d9643a'); k.cizgi(P,12,kapali=True)
    elif h in('kisa','defne'):
        SA=[(334,760),(312,660),(320,540),(380,440),(480,384),(600,372),(710,410),(790,500),(812,640),(790,760),(776,660),(752,612),(712,640),(680,590),(640,628),(600,584),(556,624),(510,586),(470,630),(430,600),(392,652),(356,690)]; k.dol(SA,sr); k.kes(SA); [k.cizgi(q,15,.05,.05,c=isk) for q in ([(400,560),(430,480),(500,440)],[(500,540),(540,460),(620,430)],[(620,540),(680,480),(740,520)],[(340,660),(344,580),(370,540)])]; k.bit(); k.cizgi(SA,13,kapali=True)
        if h=='defne':
            for s_ in(-1,1):
                for i in range(8): a=math.pi*(.5+s_*(.09+.062*i)); x,y=560+262*math.cos(a),690-292*math.sin(a); c.save(); c.translate(x,y); c.rotate(-math.degrees(a)+90*s_*-1+(28 if i%2 else -20)*s_); Q=[(0,-13),(38,-20),(70,0),(38,18),(0,11)]; Q=[(px*(1 if s_<0 else 1),py) for px,py in Q]; k.dol(Q,'#f2c14a'); k.cizgi(Q,8,kapali=True); k.cizgi([(8,0),(56,0)],5,.3,.1,c='#fff0b0'); c.restore()
    elif h in('uzun','dagin'):
        SA=[(316,800),(270,720),(292,560),(270,470),(380,410),(420,330),(520,360),(610,300),(690,360),(790,370),(800,470),(870,560),(836,700),(822,800),(790,730),(780,640),(730,560),(690,620),(640,556),(590,612),(530,560),(480,620),(430,580),(380,650),(350,740)]; k.dol(SA,sr); k.kes(SA); [k.cizgi(q,17,.05,.05,c=isk) for q in ([(380,540),(420,450),(490,410)],[(500,520),(560,420),(630,390)],[(640,520),(700,430),(770,450)],[(310,680),(330,580),(330,520)],[(800,690),(820,590),(800,540)])]; k.bit(); k.cizgi(SA,14,kapali=True)
    elif h in('orgu','topuz'):
        SA=[(330,760),(306,650),(322,510),(420,400),(570,362),(720,400),(808,510),(822,650),(800,760),(778,660),(720,580),(640,540),(565,470),(500,540),(410,590),(356,680)]; k.dol(SA,sr); k.kes(SA); [k.cizgi(q,17,.05,.05,c=isk) for q in ([(380,580),(440,490),(540,440)],[(610,450),(700,500),(770,600)],[(340,660),(352,570),(400,500)])]; k.cizgi([(565,370),(565,468)],8,.4,.4); k.bit(); k.cizgi(SA,14,kapali=True)
        if h=='orgu': P=[(330,640),(560,590),(800,640),(800,668),(560,620),(330,668)]; k.dol(P,'#3f62a8' if D.get('ufak') else '#f4e6c8'); k.cizgi(P,9,kapali=True); D.get('ufak') and [(k.dol([(562,470),(562+a*110,410),(562+a*130,470),(562+a*110,530)],'#3f62a8'),k.cizgi([(562,470),(562+a*110,410),(562+a*130,470),(562+a*110,530)],12,kapali=True)) for a in(-1,1)]; D.get('ufak') or [(c.drawCircle(x,y,15,k.boya(k.mur)),c.drawCircle(x,y,9,k.boya('#c9462c'))) for x,y in((440,628),(560,608),(690,630))]
    elif h=='dalga':
        SA=[(320,800),(286,660),(310,500),(420,390),(570,350),(720,390),(820,500),(846,660),(806,800),(786,690),(740,590),(640,520),(560,560),(440,610),(366,680)]; k.dol(SA,sr); k.kes(SA); [k.cizgi(q,20,.05,.05,c=isk) for q in ([(430,560),(520,460),(640,440)],[(600,500),(700,470),(790,580)],[(330,660),(350,540),(420,460)])]; k.bit(); k.cizgi(SA,16,kapali=True)
    c.restore()
    if I.get('ter'): t=I['ter']; [(k.dol([(x,y-34*z),(x+17*z,y+4*z),(x,y+24*z),(x-17*z,y+4*z)],'#bfeaff'),k.cizgi([(x,y-34*z),(x+17*z,y+4*z),(x,y+24*z),(x-17*z,y+4*z)],7,kapali=True)) for x,y,z in ((280,540+(t*90)%60,1.2),(250,680+(t*70)%50,.9))]
def ik(a,b,l1,l2,y=1):
    a,b=np.float64(a),np.float64(b); d=b-a; L=max(1e-3,np.hypot(*d)); u=d/L; L2=min(L,(l1+l2)*.998); b=a+u*L2 if L>L2 else b; c=(l1*l1-l2*l2+L2*L2)/(2*L2); h=math.sqrt(max(0,l1*l1-c*c)); return a+u*c+np.array([-u[1],u[0]])*h*y,b
_ACI=np.linspace(0,2*np.pi,90,endpoint=False); _YC=np.linspace(.50,1.,11); _G=np.stack([np.outer(_YC,np.cos(_ACI)).ravel(),np.outer(_YC,np.sin(_ACI)).ravel()],1); _GR=np.repeat(_YC,90)
def kol_ik(a,h,l1,l2,yan):
    '''Insan kolu (Halit 30 Ara: "ters dirsek oyle kivrilamaz asla"): dirsek hep asagida ve govdenin yaninda kalir, omuz hizasina firlamaz.
    El yakinsa kol yana acilmaz, one dogru kisalmis gorunur. El omzun ustundeyse dirsek yanda ve elden asagida. yan=-1 sol, +1 sag. Yumusak secim: poz degisirken sicramaz.'''
    a,h=np.float64(a),np.float64(h); d=h-a; L=max(1e-3,np.hypot(*d)); T=(l1+l2)*.985
    if L>T: h=a+d*T/L; d=h-a; L=T
    E=_G*l1; r2=np.hypot(*(d-E).T)/l2; hx=yan*d[0]/T; hy=d[1]/T; ox=yan*E[:,0]/l1; oy=E[:,1]/l1
    tx=.20+.62*max(0,hx)-.05*max(0,-hx); u=np.clip((hy+.25)/.55,0,1); ty=min(.92,-.05+.95*u*u*(3-2*u)+.80*max(0,1-L/T))
    if hy<0: tx+=.45*min(1,-hy*2.2)*min(1,L/T*1.3)
    C=1.1*(1-_GR)**2*4+1.6*np.clip(1-r2,0,1)**2+60*np.clip(r2-1.07,0,9)**2+1.5*(ox-tx)**2+1.2*(oy-ty)**2+3*np.clip(-ox-.02,0,1)**2
    kk=np.clip((-hy-.35)/.4,0,1); kk=kk*kk*(3-2*kk); up=.05-1.0*kk; C=C+14*np.clip(up-oy,0,2)**2      # el gercekten yukarida degilse dirsek omzun ustune cikamaz
    w=np.exp(-(C-C.min())/.10); return a+(E*w[:,None]).sum(0)/w.sum(),h
def kapli(k,A,B,cp,p0,yan,mur):
    ic,di=(A,B) if (A[0]-p0)[0]*yan<(B[0]-p0)[0]*yan else (B,A); m=[q for q in cp if (q-p0)[0]*yan>-2]; m=m if len(m)>1 else []
    if m and np.hypot(*(m[0]-di[0]))<np.hypot(*(m[-1]-di[0])): m=m[::-1]
    k.cizgi(np.vstack([np.array(m),di]) if m else di,mur,.15,.6,ham=True); k.cizgi(ic[int(len(ic)*.17):],mur*.85,.1,.6,ham=True)
def suz(A,P,r):
    'keskin bukulmede icte katlanan kenar cizgisini ayiklar (dirsekteki siyah leke)'
    m=np.array([np.hypot(*(P-a).T).min()>=ri*.90 for a,ri in zip(A,r[:,0])]); m[0]=m[-1]=True; return A[m]
def uzuv(k,a,m,b,w,renk_,golge,mur=13,sd=0,kivrim=True,kap=0):
    "omuz-dirsek-bilek: et kalinligi degisen kol/bacak"
    a,m,b=map(np.float64,(a,m,b)); P=egri([a,a+(m-a)*.5,m+(a-m)*.12,m+(b-m)*.12,m+(b-m)*.55,b]); d=np.gradient(P,axis=0); l=np.hypot(*d.T); l[l==0]=1; n=np.stack([-d[:,1]/l,d[:,0]/l],1); u=np.linspace(0,1,len(P)); r=np.interp(u,[0,.2,.5,.75,1],w)[:,None]/2; A,B=P+n*r,P-n*r
    
    if kap:
        th=math.atan2(n[0][1],n[0][0]); cp=np.array([P[0]+r[0][0]*np.array([math.cos(th+q),math.sin(th+q)]) for q in np.linspace(math.pi,0,14)]); cp=cp if np.dot(cp[7]-P[0],d[0])<0 else np.array([P[0]+r[0][0]*np.array([math.cos(th-q),math.sin(th-q)]) for q in np.linspace(math.pi,0,14)]); k.dol(np.vstack([A,B[::-1],cp]),renk_,ham=True)
    else: k.dol(np.vstack([A,B[::-1]]),renk_,ham=True)
    s=1 if n[len(n)//2][0]+n[len(n)//2][1]*.5>0 else -1; ic_=(1-.85*np.clip(u/.30,0,1))[:,None] if kap else .15; k.dol(np.vstack([P+n*r*s,(P+n*r*s*ic_)[::-1]]),golge,ham=True); (kapli(k,suz(A,P,r),suz(B,P,r),cp,P[0],kap,mur) if kap else (k.cizgi(suz(A,P,r),mur,.6,.6,ham=True),k.cizgi(suz(B,P,r),mur,.6,.6,ham=True)))
    if kivrim and np.dot(m-a,b-m)>0: e=len(P)//2; s2=np.sign((m-a)[0]*(b-m)[1]-(m-a)[1]*(b-m)[0]) or 1; q=P[e]-n[e]*r[e]*s2*-1; [k.cizgi([q,q+(P[e]-q)*.55+(np.float64((dx,dy)))],6,.6,.05,.1) for dx,dy in((0,-9),(4,8))]
def gitar(k,x,y,s=1.,ac=-24,yon=1):
    "govdenin onunde gitar; (x,y) ses deligi; sap yon tarafina ve yukari. P['onde'] icinde cagir"
    c=k.c; c.save(); c.translate(float(x),float(y)); c.scale(s*yon,s); c.rotate(ac)
    B=[(-150,0),(-140,-66),(-86,-96),(-30,-70),(6,-60),(54,-74),(92,-44),(98,0),(92,44),(54,74),(6,60),(-30,70),(-86,96),(-140,66)]; k.dol(B,'#d9822b'); k.kes(B); k.dol([(-170,20),(-60,60),(40,40),(120,10),(120,120),(-170,120)],'#a85a18'); k.cizgi([(-128,-40),(-90,-74),(-50,-66)],10,.1,.1,c='#ffc27a'); k.bit(); k.cizgi(B,13,kapali=True)
    c.drawCircle(10,0,34,k.boya(k.mur)); c.drawCircle(10,0,25,k.boya('#3a1a10')); k.dol([(-104,-26),(-84,-26),(-84,26),(-104,26)],'#4a2412',ham=True)
    S=[(60,-15),(330,-13),(330,13),(60,15)]; k.dol(S,'#5b3016',ham=True); k.cizgi(S+[S[0]],10,.9,.9,ham=True); [k.cizgi([(q,-13),(q,13)],4,.9,.9,ham=True,c='#d9c6a0') for q in range(96,326,34)]
    K_=[(330,-20),(398,-30),(410,0),(398,30),(330,20)]; k.dol(K_,'#7a4220',ham=True); k.cizgi(K_+[K_[0]],11,.9,.9,ham=True); [(c.drawCircle(q,z*40,11,k.boya(k.mur)),c.drawCircle(q,z*40,6,k.boya('#efe6d2'))) for q in(346,368,390) for z in(-1,1)]
    [k.cizgi([(-94,z*3.4),(392,z*3.0)],2.6,.9,.9,ham=True,c='#fff4dc') for z in(-3,-1.8,-.6,.6,1.8,3)]; c.restore()
def gitar_pozu(t=0,hiz=9,P=None):
    '''insan(k,ad,x,y,s,gitar_pozu(t)): bir el telde (asagi yukari vurur), bir el sapta; dirsekler dogal'''
    v=math.sin(t*hiz); q=dict(sol=(-34,262+20*v),sag=(196+4*math.sin(t*2.2),176-3*math.sin(t*2.2)),elt=('yumruk','yumruk'),ela=(-62+10*v,150),sapkolu=1,onde=lambda k,O:gitar(k,O[0]-44,O[1]+262,1.12,-20)); q.update(P or {}); return q
def kalkan_kol(k,x,y,boy,ac=0,ten=('#fbd0ae','#e39c78','#c0705a'),renk_='#3f62a8',golge_='#29437a',s=1.,tip='acik'):
    "seyirci kolu: bilek, avuc ve parmaklar gorunur (yuvarlak top el YASAK). (x,y) kolun alti"
    c=k.c; c.save(); c.translate(float(x),float(y)); c.rotate(ac); c.scale(s,s); uzuv(k,(0,0),(4,-boy*.5),(0,-boy),[84,78,70,64,58],renk_,golge_,kivrim=False); M=[(-34,-boy+10),(34,-boy+10),(32,-boy-12),(-32,-boy-12)]; k.dol(M,'#ffffff',ham=True); k.cizgi(M+[M[0]],10,.9,.9,ham=True); elcik(k,(0,-boy-14),180,tip,dict(ten=ten),1,1.15); c.restore()
def elcik(k,p,ac,tip='yumruk',D=None,ayna=1,s=1.):
    "p bilek; ac derece: parmaklarin yonu (0=asagi)"
    T,TG,_=D['ten']; c=k.c; c.save(); c.translate(float(p[0]),float(p[1])); c.rotate(ac); c.scale(ayna*s,s)
    def parmak(P,w): 
        q=egri(P); d=np.gradient(q,axis=0); l=np.hypot(*d.T); n=np.stack([-d[:,1]/l,d[:,0]/l],1); u=np.linspace(0,1,len(q)); r=(w/2*np.sqrt(np.clip(1-((u-.82)/.18).clip(0)**2,0,1)))[:,None]; Q=np.vstack([q+n*r,(q-n*r)[::-1]]); k.dol(Q,T,ham=True); k.cizgi(Q,8,.8,.8,ham=True)
    if tip in('acik','saskin'):
        ya=1.5 if tip=='saskin' else 1.
        for i,(x,L,a) in enumerate(((-24,50,-.30),(-8,60,-.10),(9,58,.08),(24,46,.28))): parmak([(x,34),(x+math.sin(a*ya)*L*.5,34+L*.5),(x+math.sin(a*ya)*L,34+L)],19)
        parmak([(-24,8),(-48,26),(-58,50)],20); A=[(-22,-10),(-31,14),(-32,40),(0,50),(32,40),(28,10),(20,-10)]; k.dol(A,T); k.dol([(8,-8),(14,20),(10,48),(32,40),(28,10),(20,-10)],TG); k.cizgi(A[:3],9,.6,.3); k.cizgi(A[4:],9,.3,.6); k.cizgi([(-14,30),(0,22),(16,26)],6,.1,.1)
    elif tip=='isaret':
        parmak([(-14,24),(-15,58),(-14,92)],20); A=[(-24,-10),(-32,18),(-28,50),(8,62),(34,46),(32,14),(20,-10)]; k.dol(A,T); k.dol([(10,-8),(16,20),(8,60),(34,46),(32,14),(20,-10)],TG); k.cizgi(A,9,kapali=True); [k.cizgi([(x,58),(x-2,36)],7,.3,.1) for x in(4,18)]; parmak([(-20,14),(-34,34),(-16,46)],18)
    else:
        A=[(-24,-10),(-36,16),(-34,48),(-8,64),(22,60),(36,40),(34,12),(20,-10)]; k.dol(A,T); k.dol([(10,-8),(18,20),(8,62),(22,60),(36,40),(34,12),(20,-10)],TG); k.cizgi(A,10,kapali=True); [k.cizgi([(x,62-abs(x)*.12),(x-2,38)],7,.3,.1) for x in(-14,3,19)]; parmak([(-30,10),(-24,32),(2,34)],19)
    c.restore()
def ayak(k,p,ac=0,yon=1,renk_='#3a2418',s=1.,sandal=None):
    c=k.c; c.save(); c.translate(float(p[0]),float(p[1])); c.rotate(ac); c.scale(yon*s,s); A=[(-34,-44),(-40,-8),(-38,8),(20,10),(92,10),(104,-10),(84,-32),(40,-42),(24,-56)]; k.dol(A,renk_); k.kes(A); sandal is False or k.dol([(-50,-6),(110,-8),(110,20),(-50,20)],'#120d14' if sandal is None else '#6b3f1f',ham=True); k.bit(); k.cizgi(A,11,kapali=True); k.cizgi([(40,-32),(70,-26),(88,-16)],8,.1,.1,c='#c98350') if sandal is None else [k.cizgi([(70+12*j,2),(74+12*j,-14)],5,.6,.2) for j in(0,1,2)]; sandal and [k.cizgi(q,11,.8,.8,c='#6b3f1f') for q in ([(-34,-30),(24,-44)],[(20,8),(50,-38)],[(-20,8),(30,-46)])]; c.restore()
def sapka(k,tip,yaw,P,D={}):
    c=k.c; gx=yaw*30
    if tip=='bone':
        A=[(322,610),(300,480),(380,360),(560,316),(740,360),(822,480),(804,610),(680,548),(560,532),(440,548)]; k.dol(A,'#a8324a'); k.kes(A); k.dol([(700,320),(860,420),(860,640),(720,560)],'#74203a'); k.bit(); k.cizgi(A,17,kapali=True); V=[(286,600),(430,536),(560,520),(690,536),(840,600),(826,652),(690,592),(560,578),(430,592),(300,652)]; k.dol(V,'#7d2438'); k.cizgi(V,15,kapali=True); F=[(770,470),(830,400),(900,430),(880,510),(800,530)]; k.dol(F,'#ffd84a'); k.cizgi(F,12,kapali=True); c.drawCircle(832,466,17,k.boya(k.mur))
        S_=[(360,1090),(560,1130),(770,1080),(800,1160),(700,1230),(560,1246),(420,1230),(330,1160)]; k.dol(S_,'#e8b03a'); k.kes(S_); [k.dol([(x,1050),(x+34,1050),(x+20,1280),(x-14,1280)],'#c9281e',ham=True) for x in range(330,820,96)]; k.bit(); k.cizgi(S_,15,kapali=True)
    elif tip=='sarik':
        s1_,s2_=D.get('sarikr',('#fffaf0','#cfc6b4'))
        A=[(268,520),(296,390),(400,280),(560,236),(724,280),(828,390),(856,520),(828,668),(700,632),(560,622),(424,632),(296,668)]
        if D.get('taylasan') and gx>-20: T_=[(770,600),(850,590),(880,760),(872,960),(886,1110),(800,1120),(806,940),(790,760)]; k.dol(T_,'#f4ecd8'); k.kes(T_); k.dol([(840,560),(900,560),(900,1160),(846,1160)],'#c9bfa8'); k.bit(); k.cizgi(T_,14,kapali=True)
        Z_=[(500,262),(520,190),(560,170),(604,190),(622,262)]; k.dol(Z_,'#c9281e'); k.cizgi(Z_,14,kapali=True); k.dol(A,s1_); k.kes(A); k.dol([(690,240),(880,340),(880,680),(740,640),(770,480)],s2_); k.nokta((560,240,860,640),18,lambda x,y:max(0,min(.36,(x-600)/600)),'#a89c86',.8)
        [k.cizgi(q,11,.15,.15) for q in ([(290,560),(420,470),(600,440),(760,380),(800,340)],[(284,470),(400,390),(560,360),(700,290)],[(350,610),(520,530),(700,500),(850,440)],[(560,580),(700,560),(846,530)],[(330,380),(440,320),(540,300)])]; k.bit(); k.cizgi(A,18,kapali=True)
    elif tip=='bork':
        A=[(330,610),(340,470),(420,320),(540,190),(620,180),(720,320),(792,470),(800,610),(560,560)]; k.dol(A,D.get('borkr',('#a8324a','#74203a'))[0]); k.kes(A); k.dol([(640,160),(840,300),(840,640),(700,600)],D.get('borkr',('#a8324a','#74203a'))[1]); [k.cizgi([(570,190),(x,590)],8,.2,.5) for x in(440,560,680)]; k.bit(); k.cizgi(A,16,kapali=True); V=[(296,600),(330,552),(430,536),(560,520),(690,536),(796,552),(832,600),(820,672),(700,628),(560,612),(424,628),(308,672)]; k.dol(V,'#7a5533'); [k.cizgi([(x,556+abs(x-560)*.1),(x+10,618+abs(x-560)*.1)],8,.8,.1,c='#c9a06a') for x in range(330,820,34)]; k.cizgi(V,14,kapali=True)
    elif tip=='gece':
        w=P.get('sallan',0)*40; A=[(326,640),(330,480),(430,370),(570,300),(760,250),(930,330+w),(990,470+w),(900,440+w),(800,470),(806,640),(560,560)]; k.dol(A,'#5b8fd6'); k.kes(A); [k.dol([(x,200),(x+50,200),(x+130,700),(x+70,700)],'#ffffff',ham=True) for x in range(240,960,140)]; k.dol([(700,240),(1000,300),(1000,700),(740,640)],'#2b4f8f',.35); k.bit(); k.cizgi(A,16,kapali=True); c.drawCircle(975,495+w,46,k.boya(k.mur)); c.drawCircle(975,495+w,34,k.boya('#ffe03a')); V=[(306,600),(560,540),(822,600),(824,676),(560,612),(306,676)]; k.dol(V,'#ffffff'); k.cizgi(V,14,kapali=True)
    elif tip=='migfer':
        A=[(300,650),(306,480),(390,350),(560,300),(730,350),(814,480),(820,650),(760,600),(560,560),(360,600)]; k.dol(A,'#d6a640'); k.kes(A); k.dol([(640,300),(860,420),(860,680),(700,600)],'#9a6a22'); k.nokta((300,300,820,650),14,lambda x,y:.25,'#7a4f18',.8); k.bit(); k.cizgi(A,17,kapali=True)
        V=[(292,610),(560,540),(828,610),(830,668),(560,604),(290,668)]; k.dol(V,'#b5852e'); k.cizgi(V,14,kapali=True)
        for a in(-1,1): Y=[(560+a*250,640),(560+a*262,820),(560+a*190,880),(560+a*170,700)]; k.dol(Y,'#c9963a'); k.cizgi(Y,13,kapali=True)
        T=[(470,330),(500,170),(560,120),(660,150),(720,250),(650,320)]; k.dol(T,P.get('tuy','#c9281e')); k.cizgi(T,14,kapali=True); [k.cizgi([(520+i*40,300),(560+i*30,170)],7,.6,.6) for i in range(4)]
    elif tip=='silindir':
        A=[(330,600),(350,120),(774,120),(794,600)]; k.dol(A,'#1c1820'); k.kes(A); k.dol([(640,100),(820,100),(820,620),(680,620)],'#0e0c12'); k.bit(); k.cizgi(A+[A[0]],16,.9,.9,ham=True); R_=[(338,470),(786,470),(790,540),(334,540)]; k.dol(R_,'#7d1f3a',ham=True); k.cizgi(R_+[R_[0]],12,.9,.9,ham=True)
        V=[(230,600),(560,560),(894,600),(880,660),(560,620),(244,660)]; k.dol(V,'#1c1820'); k.cizgi(V,15,kapali=True)
def insan(k,ad,x,y,s,P,on=None):
    """P: kalca(dx,dy) egim(derece) sol/sag=(x,y) el hedefi (omuz ortasina gore), elt=(tip,tip) ela=(aci,aci) dirsek: ARTIK YOK, kol_ik kendisi bulur; onde=f(k,O): govdenin onu, kollarin arkasi (gitar, kutu) aysol/aysag=(x,y) topuk acisi, diz, bas=(aci), yaw, yon, I"""
    D=KADRO[ad]; ONL,ONLG=D.get('palto') or (D['renk'] if D['ust']=='onluk' and 'renk' in D else (_ONL,_ONLG)); b=D.get('boy',1.); sis=D.get('sis',1.); c=k.c; eski,ks=k.kal,k.sade; k.kal=1.0; k.sade=s<.75; c.save(); c.translate(x,y); yon=P.get('yon',1); c.scale(s*yon,s); T,TG,TG2=D['ten']
    kx,ky=P.get('kalca',(0,0)); BC=430*b; K=np.float64((kx,-BC+ky-20)); eg=math.radians(P.get('egim',0)); GV=330*b; O=K+np.float64((math.sin(eg)*GV,-math.cos(eg)*GV)); ust=D['ust']; pn=D['pant']; pg=koyu(pn,.62)
    # bacaklar (uzun etekte yalniz etegin altindan gorunur)
    uzn=ust in('tunik','kurk') and D.get('uzunluk') and not P.get('etekb'); uzn and (c.save(),c.clipRect(skia.Rect(-900,float(K[1]+270*b),900,400)))
    for i,(q,tz) in enumerate((('aysol',-1),('aysag',1))):
        f=np.float64(P.get(q,(tz*62,0))[:2]); ta=P.get(q,(0,0,0))[2] if len(P.get(q,(0,0)))>2 else 0; ho=K+np.float64((tz*44*sis*b,6)); dz,ff=ik(ho,f+np.float64((0,-52)),BC*.468,BC*.468,P.get('diz',(-1,-1))[i]); cb=D['ust'] in('tunik','toga','kurk') and not D.get('uzunkol'); uzuv(k,ho,dz,ff,[118*sis*b,112*sis*b,86*b,80*b,76*b] if not cb else [104*sis*b,96*sis*b,72*b,68*b,50*b],*((pn,pg) if tz<0 else (pg,koyu(pn,.5))) if not cb else ((T,TG) if tz<0 else (TG,TG2)))
        if D['ust']=='kurk' and not D.get('ilkel'): dv=(dz-ff)/max(np.hypot(*(dz-ff)),1e-3); nv=np.array([-dv[1],dv[0]]); u_=ff+dv*120*b; Q=np.vstack([ff+nv*34*b,u_+nv*50*b,[u_+nv*50*b*(1-2*j/6)+dv*(18*b if j%2 else 0) for j in range(7)],u_-nv*50*b,ff-nv*34*b]); k.dol(Q,'#7a5533' if tz<0 else '#553820',ham=True); k.cizgi(np.vstack([Q,Q[:1]]),10,.8,.8,ham=True); [k.cizgi([ff+dv*h*b+nv*38*b,ff+dv*(h+16)*b-nv*42*b],6,.8,.8,c='#e0c08a',ham=True) for h in(26,62)]
        if D.get('pabuc'): ayak(k,ff+np.float64((0,52)),ta,P.get('ayon',(1,1))[i],D['pabuc'],s=.95*(b**.5))
        elif P.get('ciplak_ayak') or D.get('ilkel') or D['ust'] in('tunik','toga'): ayak(k,ff+np.float64((0,52)),ta,P.get('ayon',(1,1))[i],T if tz<0 else TG,s=.92*(b**.5),sandal=not(P.get('ciplak_ayak') or D.get('ilkel')))
        else: ayak(k,ff+np.float64((0,52)),ta,P.get('ayon',(1,1))[i],'#7a5533' if D['ust']=='kurk' else '#3a2418',s=.92*(b**.5))
    uzn and c.restore()
    # govde
    om=np.float64((math.cos(eg),math.sin(eg))); up=np.float64((math.sin(eg),-math.cos(eg))); G=lambda u,v:K+om*u*b*sis+up*v*b  # yerel: u yan, v yukari
    OW=98; so,sa=G(-OW,276),G(OW,276); elh=[np.float64(P.get('sol',(-150,330))),np.float64(P.get('sag',(150,330)))]; rk=D.get('renk',('#888888','#555555')); ciplak=ust in('tunik','toga','kurk'); kolr={'tunik':rk,'toga':('#fffdf5','#c3cfe0'),'kurk':rk,'onluk':(ONL,ONLG),'yelek':('#ffffff','#b9c9da'),'kazak':('#d99a2b','#a06a18'),'tulum':('#e8dcc0','#b5a680'),'kazakk':('#2f8f86','#1d5f5c')}[ust]; dr=P.get('dirsek',(1,-1)); on_=P.get('kolon',(1,1)); el_uc=[]; ck=ciplak and not D.get('uzunkol')
    def kol(i):
        a=(so,sa)[i]; h=O+elh[i]*b; dz,bl=kol_ik(a,h,175*b,168*b,(-1,1)[i]); uzuv(k,a,dz,bl,[92*sis*b,88*sis*b,74*b,68*b,62*b] if not ck else [84*sis*b,82*sis*b,66*b,62*b,50*b],*(kolr if not ck else (T,TG)),kap=(-1,1)[i],kivrim=not ck)
        if ck and not(D.get('ilkel') and i==0): e=a+(dz-a)*(.64 if not D.get('ilkel') else .30); dv=(dz-a)/max(np.hypot(*(dz-a)),1e-3); nv=np.array([-dv[1],dv[0]]); r1=52*sis*b; uzuv(k,a,a+(e-a)*.5,e,[96*sis*b,98*sis*b,100*sis*b,102*sis*b,104*sis*b],*kolr,kap=(-1,1)[i],kivrim=False); Z=np.array([e+nv*r1*(1-2*u/6)+dv*(16*b if ust=='kurk' and u%2 else 0) for u in range(7)]); k.dol(np.vstack([Z,e-nv*r1*.98-dv*6,e+nv*r1*.98-dv*6]),kolr[0],ham=True) if ust=='kurk' else None; k.cizgi(Z,10,.7,.7,ham=True)
        yo=bl-dz; ac=P.get('ela',(None,None))[i]; ac=math.degrees(math.atan2(-yo[0],yo[1])) if ac is None else ac
        d=yo/max(np.hypot(*yo),1e-3); n=np.array([-d[1],d[0]])
        if ck: return (bl+d*2,ac)
        MA=[bl-d*20+n*34*b,bl+d*6+n*36*b,bl+d*6-n*36*b,bl-d*20-n*34*b]; k.dol(MA,'#ffffff' if ust in('onluk','yelek') else D.get('cubbe') or kolr[1],ham=True); k.cizgi(MA+[MA[0]],10,.9,.9,ham=True); return (bl+d*8,ac)
    def eli(i,u): P.get('elsiz') or elcik(k,u[0],u[1],P.get('elt',('yumruk','yumruk'))[i],D,(1,-1)[i],1.12*(b**.6))
    for i in(0,1):
        if not on_[i]: u=kol(i); eli(i,u); el_uc.append((i,u))
    if ust=='onluk':
        TG_=[G(-60,316),G(-126,296),G(-120,180),G(-104,60),G(-128,-120),G(-150,-250),G(0,-262),G(150,-250),G(128,-120),G(104,60),G(120,180),G(126,296),G(60,316)]; k.dol(TG_,ONL); k.kes(TG_); k.dol([G(60,330),G(170,330),G(170,-280),G(60,-280),G(84,-100),G(64,60),G(86,200)],ONLG); k.dol([G(-52,330),G(52,330),G(10,40),G(6,-40),G(-6,-40),G(-10,40)],'#e6eef5',ham=True)
        if D['kravat']: k.dol([G(-12,300),G(12,300),G(22,160),G(0,90),G(-22,160)],D['kravat']); k.cizgi([G(-12,300),G(12,300),G(22,160),G(0,90),G(-22,160)],7,kapali=True)
        k.bit(); k.cizgi(TG_,13,kapali=True); k.cizgi([G(0,60),G(2,-100),G(-2,-258)],10,.7,.6); [k.cizgi([(*G(a*54,318),1),(*G(a*86,250),1),(*G(a*54,226),1),(*G(a*64,206),1),(*G(a*4,60),1)],9,.6,.6) for a in(-1,1)]; [c.drawCircle(*map(float,G(-16,v)),8,k.boya(k.mur)) for v in(20,-50,-120)]; ce=[G(44,-60),G(100,-60),G(108,-140),G(46,-144)]; k.dol(ce,koyu(ONLG,.95),ham=True); k.cizgi(ce+[ce[0]],8,.8,.8,ham=True); ce=[G(-100,-60),G(-46,-60),G(-46,-144),G(-108,-140)]; k.cizgi(ce+[ce[0]],8,.8,.8,ham=True); k.cizgi([G(-100,40),G(-70,20),G(-50,22)],8,.4,.05)
    elif ciplak:
        kdn=D.get('kadin'); bel=66 if kdn else 92; uz_=P.get('etekb') or (-330 if D.get('uzunluk') or ust=='toga' else -190); sal=P.get('etek',0); ew=(150 if uz_<-250 else 138); RR=('#fffdf5','#c3cfe0') if ust=='toga' else rk
        if ust=='kurk': alt=[G(ew-(2*ew)*j/12+sal,uz_+(34 if j%2 else 0)) for j in range(13)]
        else: alt=[G(ew+sal,uz_),G(ew*.5+sal,uz_-14),G(sal,uz_),G(-ew*.5+sal,uz_-14),G(-ew+sal,uz_)]
        TG_=np.vstack([egri([G(-50,316),G(-122,296),G(-114,190),G(-bel,60),G(-bel-16,-40),G(-ew+sal,uz_)]),np.array(alt[::-1]),egri([G(ew+sal,uz_),G(bel+16,-40),G(bel,60),G(114,190),G(122,296),G(50,316)])]); k.dol(TG_,RR[0],ham=True); k.kes(yol(TG_)); k.dol([G(54,330),G(190,330),G(200,uz_-60),G(60+sal,uz_-60),G(50,-60),G(66,100)],RR[1]); [k.cizgi([G(x_,-30),G(x_*1.35+sal,uz_+10)],8,.1,.5) for x_ in(-62,-18,34,78)]
        if D.get('ilkel'): Oy=[G(-190,352),G(56,340),G(40,300),G(6,262),G(-44,214),G(-84,172),G(-150,130)]; k.dol(Oy,T,ham=True); k.dol([G(-20,330),G(56,340),G(40,300),G(6,262),G(-22,236)],TG,ham=True); Kz=[G(48,318),G(32,290),G(22,296),G(4,258),G(-10,262),G(-30,222),G(-46,228),G(-66,184),G(-80,190),G(-112,150)]; k.cizgi(Kz,11,.7,.7,ham=True); k.cizgi([G(-86,268),G(-52,262),G(-20,274)],7,.1,.3)
        else: k.dol([G(-52,330),G(52,330),G(30,268),G(0,252),G(-30,268)],T); k.cizgi([G(-54,322),G(-30,266),G(0,250),G(30,266),G(54,322)],10,.6,.6)
        if D.get('cubbe'): Q_=[G(-30,300),G(30,300),G(34,60),G(40,-60),G(62+sal,uz_-20),G(-34+sal,uz_-20),G(-30,-60),G(-28,60)]; k.dol(Q_,D['cubbe'],ham=True); k.dol([G(8,300),G(30,300),G(34,60),G(40,-60),G(62+sal,uz_-20),G(24+sal,uz_-20)],koyu(D['cubbe'],.82),ham=True); [k.cizgi([G(a_,b_) for a_,b_ in q],9,.8,.8,ham=True) for q in (((-30,300),(-28,60),(-30,-60),(-34+sal,uz_)),((30,300),(34,60),(40,-60),(62+sal,uz_)))]; k.cizgi([G(4,240),G(6,20)],6,.6,.6)
        if ust=='kurk': r_=np.random.default_rng(3); [k.cizgi([G(x_,v_),G(x_+8,v_-20)],7,.8,.1,c=koyu(RR[1],.8)) for x_,v_ in zip(r_.uniform(-110,110,34),r_.uniform(uz_+20,240,34))]; [k.cizgi([G(x_-60*0,v_),G(x_+5,v_-16)],6,.8,.1,c='#f0d8a8') for x_,v_ in zip(r_.uniform(-100,40,16),r_.uniform(uz_+20,240,16))]
        k.bit(); k.cizgi(np.vstack([TG_,TG_[:1]]),13,.9,.9,ham=True)
        q=[G(-bel-6,-6),G(bel+6,-6),G(bel+8,-34),G(-bel-8,-34)]; k.dol(q,D.get('kusak') or ('#6b3f1f' if ust!='toga' else '#d8c8a0'),ham=True); k.cizgi(q+[q[0]],8,.8,.8,ham=True)
        if ust=='kurk' and not D.get('ilkel'): [ (k.dol([G(x_-9,214+abs(x_)*.5),G(x_+9,214+abs(x_)*.5),G(x_,176+abs(x_)*.5)],'#fff4e0',ham=True),k.cizgi([G(x_-9,214+abs(x_)*.5),G(x_+9,214+abs(x_)*.5),G(x_,176+abs(x_)*.5),G(x_-9,214+abs(x_)*.5)],6,.8,.8,ham=True)) for x_ in(-44,-22,0,22,44)]
        if ust=='toga':
            TO=[G(-126,300),G(-60,322),G(-20,300),G(60,140),G(128,-20),G(150,-160),G(60+sal,uz_-6),G(-ew+sal,uz_-4),G(-bel-26,-80),G(-110,120)]; k.dol(TO,rk[0]); k.kes(TO); k.dol([G(150,60),G(170,-400),G(-20,-400),G(40,-160)],rk[1]); [k.cizgi(egri([G(-100+j*22,290-j*8),G(-40+j*30,60-j*40),G(-70+j*40+sal,uz_)]),9,.2,.4,c=koyu(rk[1],.7) if rk[0]!='#fffdf5' else '#8fa0ba',ham=True) for j in range(4)]; k.bit(); k.cizgi(TO,13,kapali=True); k.cizgi([G(-24,298),G(56,136),G(122,-22),G(142,-158)],30,.9,.9,c=k.mur); k.cizgi([G(-24,298),G(56,136),G(122,-22),G(142,-158)],17,.9,.9,c=D['serit'])
    else:
        R={'yelek':('#7a3f2a','#4f2618'),'kazak':kolr,'tulum':(pn,pg),'kazakk':kolr}[ust]; bel=62 if D.get('kadin') else 84; TG_=[G(-56,314),G(-118,296),G(-112,190),G(-bel-8,90),G(-92,-30),G(0,-40),G(92,-30),G(bel+8,90),G(112,190),G(118,296),G(56,314)]; k.dol(TG_,kolr[0] if ust=='tulum' else R[0]); k.kes(TG_); k.dol([G(50,330),G(150,330),G(150,-60),G(40,-60),G(56,100),G(70,200)],kolr[1] if ust=='tulum' else R[1])
        if ust=='yelek': k.dol([G(-50,330),G(50,330),G(0,150)],'#ffffff',ham=True); k.dol([G(-12,300),G(12,300),G(16,200),G(0,160),G(-16,200)],D['kravat']); k.cizgi([(*G(-52,320),1),(*G(0,146),1),(*G(52,320),1)],10,.8,.8); [c.drawCircle(*map(float,G(0,v)),8,k.boya(k.mur)) for v in(110,60,10)]
        if ust=='tulum': B=[G(-66,210),G(66,210),G(92,60),G(96,-60),G(-96,-60),G(-92,60)]; k.dol(B,R[0],ham=True); k.dol([G(20,210),G(66,210),G(92,60),G(96,-60),G(30,-60)],R[1],ham=True); k.cizgi(B+[B[0]],10,.8,.8,ham=True); [k.cizgi([G(a*56,206),G(a*74,316)],24,.9,.9,c=R[0],ham=True) for a in(-1,1)]; [k.cizgi([G(a*56+q,206),G(a*74+q,316)],7,.9,.9,ham=True) for a in(-1,1) for q in(-12,12)]; [c.drawCircle(*map(float,G(a*56,200)),10,k.boya('#ffd54a')) for a in(-1,1)]; ce=[G(-34,160),G(34,160),G(30,90),G(-30,90)]; k.cizgi(ce+[ce[0]],8,.8,.8,ham=True)
        if ust in('kazak','kazakk'): [k.cizgi([G(-96,v),G(0,v-14),G(96,v)],7,.2,.2) for v in(-10,-26)]; k.cizgi([G(-54,318),G(0,284),G(54,318)],14,.8,.8,c=koyu(R[0],.6))
        k.bit(); k.cizgi(TG_,13,kapali=True)
        if ust!='tulum' and not D.get('kadin'): q=[G(-90,-26),G(90,-26),G(92,-52),G(-92,-52)]; k.dol(q,'#3a2418',ham=True); k.cizgi(q+[q[0]],8,.8,.8,ham=True); q=[G(-14,-22),G(14,-22),G(14,-56),G(-14,-56)]; k.dol(q,'#f2c14a',ham=True); k.cizgi(q+[q[0]],7,.9,.9,ham=True)
    # boyun, bas
    bs=.305*D.get('basb',1.)*(b**.35); ba=P.get('bas',0)+math.degrees(eg)*.35; N=G(0,318); NN=[G(-34 if not D.get('kadin') else -24,300),G(-32 if not D.get('kadin') else -22,350),G(32 if not D.get('kadin') else 22,350),G(34 if not D.get('kadin') else 24,300),G(0,276)]; k.dol(NN,TG2); k.cizgi([NN[0],NN[1]],10,.6,.6); k.cizgi([NN[3],NN[2]],10,.6,.6)
    if ust in('onluk','yelek'): [ (k.dol([G(a*4,300),G(a*40,344),G(a*54,312),G(a*34,268)],'#ffffff' if a<0 else '#cfdcea',ham=True),k.cizgi([(*G(a*4,300),1),(*G(a*40,344),1),(*G(a*54,312),1),(*G(a*34,268),1),(*G(a*4,300),1)],8,.8,.8)) for a in(-1,1)]
    c.save(); c.translate(float(N[0]),float(N[1])); c.rotate(ba); c.translate(0,-22); c.scale(bs*(1.22 if D.get('ufak') else 1),bs*(.90 if D.get('ufak') else 1)); c.translate(-562,-1075); ky_=k.kal; k.kal=1.6; sac_arka(k,D); bas(k,D,P.get('I',{}),P.get('yaw',0)); D.get('sapka') and sapka(k,D['sapka'],P.get('yaw',0),P,D); k.kal=ky_; c.restore()
    sk=P.get('sapkolu'); us=kol(sk) if sk is not None else None      # sapi tutan kol: once kol, sonra esya, en son el
    if P.get('onde'): c.save(); P['onde'](k,O); c.restore()
    if sk is not None: eli(sk,us)
    for i in(0,1):
        if on_[i] and i!=sk:
            u=kol(i); 
            if on and i in on: c.save(); on[i](k,u); c.restore()
            eli(i,u)
    c.restore(); k.kal,k.sade=eski,ks
def koyu(h,q): h=h.lstrip('#'); return '#%02x%02x%02x'%tuple(int(int(h[i:i+2],16)*q) for i in(0,2,4))
def yuru(t,adim=150,hiz=1.7,kos=0):
    "yandan yuruyus: iki ayagin yeri, kalca inis cikisi, kol sallanmasi"
    f=(t*hiz)%1; R={}
    def ay(p):
        p%=1
        if p<.5: return (adim*(1-4*p)*1.,0,0 if p>.08 else -14*(1-p/.08))
        u=(p-.5)/.5; return (adim*(-1+2*u),-(46+40*kos)*math.sin(math.pi*u),28*(1-u)-14*u)
    return dict(aysol=ay(f),aysag=ay(f+.5),kalca=(0,-abs(math.sin(2*math.pi*f))*14+18+(10*kos)),f=f)
POST=('#c4945e','#93683a','#f0d6a8')
def yavru_bas(k,x,y,s,goz=1.,kulak=0,dil=0,egik=0,uzgun=0,bak=(0,0),P=POST,ayna=1):
    c=k.c; c.save(); c.translate(x,y); c.rotate(egik); c.scale(s*ayna,s); ks=k.kal; k.kal=1.15
    for a in(-1,1):
        Q=[(a*46,-86),(a*92,-100-10*kulak),(a*(134+6*kulak),-40+30*(1-kulak)-40*kulak),(a*(128+10*kulak),24-90*kulak),(a*104,34-60*kulak),(a*78,-20)]; k.dol(Q,koyu(P[1],.85)); k.cizgi(Q,12,kapali=True)
    H=[(-88,-20),(-72,-82),(0,-106),(72,-82),(88,-20),(78,40),(44,84),(0,98),(-44,84),(-78,40)]; k.dol(H,P[0]); k.kes(H); k.dol([(34,-120),(110,-120),(110,120),(30,120),(56,40),(48,-40)],P[1]); k.dol([(-14,-110),(14,-110),(20,-30),(0,-10),(-20,-30)],P[2]); k.bit(); k.cizgi(H,13,kapali=True)
    M=[(-54,34),(-34,4),(0,-4),(34,4),(54,34),(40,74),(0,88),(-40,74)]; k.dol(M,P[2]); k.cizgi([(-54,34),(-40,74),(0,88),(40,74),(54,34)],7,.2,.2)
    if dil: D_=[(-14,56),(14,56),(16,84+18*dil),(0,96+20*dil),(-16,84+18*dil)]; k.dol(D_,'#ef7f86'); k.cizgi(D_,8,kapali=True)
    N=[(-24,4),(0,-6),(24,4),(12,26),(0,32),(-12,26)]; k.dol(N,k.mur); k.cizgi([(-10,4),(4,2)],6,.2,.2,c='#ffffff'); k.cizgi([(0,30),(0,48),(-22,58)],7,.5,.2); k.cizgi([(0,48),(22,58)],7,.5,.2)
    for a in(-1,1):
        ex,ey=a*40,-24
        if goz<.15: k.cizgi([(ex-20,ey),(ex,ey+10),(ex+20,ey)],10,.3,.3)
        else:
            h=24*goz; k.c.save(); k.c.translate(ex,ey); k.c.scale(1,goz**.6); k.c.drawCircle(0,0,25,k.boya(k.mur)); k.c.drawCircle(0,0,20,k.boya('#4a2a18')); k.c.drawCircle(bak[0]*5,bak[1]*5,13,k.boya(k.mur)); k.c.drawCircle(-7+bak[0]*4,-8,8,k.boya('#ffffff')); k.c.drawCircle(8,8,4,k.boya('#ffffff')); k.c.restore()
            if goz<.75: k.cizgi([(ex-26,ey-8),(ex,ey-26*goz-4),(ex+26,ey-8)],9,.3,.3)
        k.cizgi([(ex-a*22,ey-40-8*uzgun),(ex+a*6,ey-42+4*uzgun),(ex+a*24,ey-34+14*uzgun)],9,.2,.1)
    k.kal=ks; c.restore()
def yavru(k,x,y,s,poz='otur',t=0,yon=1,P=POST,battaniye=None,**b):
    "y = yer cizgisi. otur | yat | ayak(yuru=0..1, titre)"
    c=k.c; c.save(); c.translate(x,y); c.scale(s*yon,s); ks=k.kal; k.kal=1.1; q=math.sin
    def bacak(p,w=44,cc=None): Q=egri(p); d=np.gradient(Q,axis=0); l=np.hypot(*d.T); l[l==0]=1; n=np.stack([-d[:,1]/l,d[:,0]/l],1); A,B=Q+n*w/2,Q-n*w/2; k.dol(np.vstack([A,B[::-1]]),cc or P[0],ham=True); k.cizgi(A,10,.7,.7,ham=True); k.cizgi(B,10,.7,.7,ham=True); z=Q[-1]; F=[(z[0]-w*.6,z[1]-6),(z[0]-w*.4,z[1]-26),(z[0]+w*.3,z[1]-26),(z[0]+w*.8,z[1]-8),(z[0]+w*.6,z[1]+6),(z[0]-w*.5,z[1]+6)]; k.dol(F,P[2]); k.cizgi(F,9,kapali=True)
    def kuyruk(p,w=34): Q=egri(p); d=np.gradient(Q,axis=0); l=np.hypot(*d.T); n=np.stack([-d[:,1]/l,d[:,0]/l],1); r=(w/2*np.linspace(1,.35,len(Q)))[:,None]; V=np.vstack([Q+n*r,(Q-n*r)[::-1]]); k.dol(V,P[1],ham=True); k.cizgi(np.vstack([V,V[:1]]),10,.8,.8,ham=True)
    if poz=='otur':
        w=b.get('salla',1)*q(t*14); kuyruk([(70,-40),(130,-60-20*w),(170,-120+40*w)]); G_=[(-50,-230),(-78,-130),(-92,-40),(-60,0),(60,0),(96,-40),(82,-130),(50,-230)]; k.dol(G_,P[0]); k.kes(G_); k.dol([(20,-240),(110,-240),(110,10),(30,10),(50,-120)],P[1]); k.dol([(-30,-220),(26,-220),(34,-120),(0,-70),(-36,-120)],P[2]); k.bit(); k.cizgi(G_,13,kapali=True); [bacak([(a*30,-120),(a*34,-60),(a*32,-6)],42) for a in(-1,1)]; yavru_bas(k,b.get('bx',0),-290+3*q(t*3),1.1,b.get('goz',1),b.get('kulak',0),b.get('dil',0),b.get('egik',0),b.get('uzgun',0),b.get('bak',(0,0)),P)
    elif poz=='yat':
        n=4*q(t*2.2); kuyruk([(150,-40),(210,-24),(250,-10+6*b.get('salla',0)*q(t*8))]); G_=[(-110,-40),(-80,-120-n),(20,-150-n),(130,-120-n),(178,-50),(160,0),(-100,0)]; k.dol(G_,P[0]); k.kes(G_); k.dol([(40,-160),(200,-160),(200,10),(20,10),(90,-60)],P[1]); k.bit(); k.cizgi(G_,13,kapali=True); k.cizgi([(96,-14),(90,-70),(130,-90)],9,.2,.2)
        if battaniye: Bt=[(-60,-126-n),(20,-166-n),(140,-138-n),(200,-50),(196,4),(140,-12),(100,8),(50,-10),(0,8),(-50,-8),(-74,-60)]; k.dol(Bt,battaniye[0]); k.kes(Bt); k.dol([(90,-170),(220,-170),(220,20),(60,20),(120,-70)],battaniye[1]); r_=np.random.default_rng(2); [k.cizgi([(u,v),(u+6,v+18)],6,.8,.1,c=koyu(battaniye[1],.75)) for u,v in zip(r_.uniform(-50,190,22),r_.uniform(-140,-20,22))]; k.bit(); k.cizgi(Bt,12,kapali=True)
        [bacak([(-70+a*20,-30),(-130+a*20,-14),(-176+a*24,-4)],38) for a in(0,1)]; yavru_bas(k,-130+b.get('bx',0),-92+n*.4-b.get('kalk',0)*60,1.05,b.get('goz',.4),b.get('kulak',0),b.get('dil',0),b.get('egik',-8),b.get('uzgun',1),b.get('bak',(0,.4)),P)
    else:
        yu=b.get('yuru',0); tt=b.get('titre',0); hz=b.get('hiz',2.6); f=lambda p:(46*yu*q(6.283*(t*hz+p)),-26*yu*max(0,math.cos(6.283*(t*hz+p)))); zy=-abs(q(6.283*t*hz))*18*yu+tt*3*q(t*45); wob=tt*4*q(t*31); w=b.get('salla',1)*q(t*13)
        kuyruk([(130,-170+zy),(180,-210+zy-10*w),(196,-270+zy+24*w)]); 
        for px,ph in((-70,.5),(100,0)): d_=f(ph); bacak([(px,-110+zy),(px+d_[0]*.5+wob,-60),(px+d_[0],-4+d_[1])],42,P[1])
        G_=[(-130,-150+zy),(-90,-206+zy),(20,-200+zy),(120,-206+zy),(156,-140+zy),(120,-84+zy),(0,-76+zy),(-100,-88+zy)]; k.dol(G_,P[0]); k.kes(G_); k.dol([(-140,-100+zy),(170,-120+zy),(170,-60),(-140,-60)],P[2]); k.dol([(60,-220+zy),(170,-220+zy),(170,-70),(80,-70),(116,-140+zy)],P[1]); k.bit(); k.cizgi(G_,13,kapali=True)
        for px,ph in((-104,0),(130,.5)): d_=f(ph); bacak([(px,-120+zy),(px+d_[0]*.5-wob,-60),(px+d_[0],-2+d_[1])],44)
        yavru_bas(k,-150+b.get('bx',0),-234+zy+b.get('basy',0)+4*q(t*3),1.05,b.get('goz',1),b.get('kulak',.2),b.get('dil',0),b.get('egik',0),b.get('uzgun',0),b.get('bak',(-.4,0)),P)
    k.kal=ks; c.restore()
if __name__=='__main__':
    k=Kagit(2); k.c.drawRect(skia.Rect(0,0,W,H),k.boya('#7fb6b0')); q=dict(sol=(-120,320),sag=(120,320))
    for i,ad in enumerate(('romali','fulon','romalik','vespa','titus')): insan(k,ad,115+i*212,640,.60,dict(I=dict(gul=.5),yaw=(-.3,.3)[i%2],**(q if i%2 else dict(sol=(-150,100),sag=(130,330),dirsek=(-1,-1),elt=('acik','yumruk'),ela=(180,None)))))
    for i,ad in enumerate(('avci','ana','oglan','dede','romali3')): insan(k,ad,115+i*212,1280,.60,dict(I=dict(gul=.5),yaw=(.3,-.3)[i%2],**(q if i%2 else dict(sol=(-150,300),sag=(190,150),dirsek=(1,1)))))
    for i,ad in enumerate(('vet','kazici','fulon2')): insan(k,ad,115+i*200,1880,.55,dict(I=dict(gul=.5)))
    yavru(k,680,1620,.8,'otur',.1,dil=1,egik=8); yavru(k,900,1620,.8,'yat',.3,battaniye=('#c9a06a','#93703f')); yavru(k,780,1880,.8,'ayak',.1,yuru=1,dil=1); k.kaydet('kadro.png')
