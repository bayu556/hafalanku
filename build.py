# Jalankan: python3 build.py  -> hasil di folder docs/ untuk GitHub Pages
import re,json,os,shutil
src=open('index.html').read()
ver=re.search(r"const VERSION='([^']+)'",src).group(1)
os.makedirs('docs',exist_ok=True)
head='<!doctype html>\n<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<link rel="manifest" href="manifest.json"><meta name="theme-color" content="#8fb8f2"><link rel="icon" href="icon.svg">\n<style>body{margin:0}[hidden]{display:none!important}</style></head><body>\n'
open('docs/index.html','w').write(head+src+'\n</body></html>\n')
json.dump({'version':ver},open('docs/version.json','w'))
json.dump({'name':'Hafalanku','short_name':'Hafalanku','start_url':'./','display':'standalone','background_color':'#fdf6de','theme_color':'#8fb8f2','icons':[{'src':f'icon-{n}.png','sizes':f'{n}x{n}','type':'image/png'} for n in (192,512)]},open('docs/manifest.json','w'))
for f in ('icon.svg','icon-192.png','icon-512.png','sw.js','privasi.html'): shutil.copy('assets/'+f,'docs/'+f)
