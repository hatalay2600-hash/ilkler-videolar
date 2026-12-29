"""Kutuk ustunde denge oyunu, basrolde Halit (hareket: deneme.py)"""
import rol_hareket as d, os, json
if os.environ.get('BEL'): d.BEL=json.loads(os.environ['BEL'])
ROL=dict(
 den=(lambda k,i:d.oyun(k,i,122),122,(1100,1060),66,[[0,'gulen'],[1.05,'saskin'],[1.72,'merakli'],[2.35,'gulen'],[3.0,'saskin','bagir'],[5.0,'saskin'],[5.98,'gulen'],[7.02,'merakli'],[7.60,'duz'],[8.05,'saskin','O'],[8.5,'uzgun'],[8.85,'saskin','bagir']]),
 otur=(lambda k,i:d.otur(k,i,68),68,(1100,1060),58,[[0,'saskin','A'],[.36,'uzgun'],[1.05,'saskin','bagir'],[3.45,'uzgun'],[3.85,'uzgun','U'],[4.32,'uzgun'],[4.62,'duz'],[5.05,'gulen']]))
