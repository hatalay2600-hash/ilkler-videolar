"""python3 ses_duzelt.py video.mp4 : sesi -14.3 LUFS yapar (sinirlayici ile), goruntuye dokunmaz"""
import sys,subprocess as S,re,os
v=sys.argv[1]; o=S.run(['ffmpeg','-hide_banner','-i',v,'-af','loudnorm=print_format=summary','-f','null','-'],capture_output=True,text=True).stderr; l=float(re.search(r'Input Integrated:\s+(-?[\d.]+)',o)[1]); g=-14.3-l; print('ses',l,'->',g)
if abs(g)>.8: t=v[:-4]+'_t.mp4'; S.run(['ffmpeg','-nostdin','-v','error','-y','-i',v,'-c:v','copy','-af',f'volume={g}dB,alimiter=limit=0.84:level=false','-c:a','aac','-b:a','192k','-movflags','+faststart',t],check=True); os.replace(t,v)
