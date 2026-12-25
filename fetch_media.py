"""Run once on your computer: saves your trailer thumbnail and itch.io images into assets/."""
import urllib.request as u
P='https://img.itch.zone/aW1hZ2UvNTY2MjQyMC8zNDc2OD'
files={'trailer.jpg':'https://i.ytimg.com/vi/5IScdO3YiSs/maxresdefault.jpg'}
for i,p in enumerate(['Y0MC5wbmc=/347x500/In4S8Y.png','Y0MS5wbmc=/347x500/WfCCo8.png','YzOS5wbmc=/347x500/%2FXRt9c.png','Y1NC5wbmc=/347x500/y1RlDp.png'],1):files[f'shot{i}.png']=P+p
for name,url in files.items():
    try:
        data=u.urlopen(u.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read()
        open('assets/'+name,'wb').write(data);print('saved',name)
    except Exception as e:print('failed',name,e)
