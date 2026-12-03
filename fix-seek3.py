with open('/sessions/rcw-01kmcbdgdpgbuxhvdejqnvuo/mnt/angaduday-site/index.html', 'r') as f:
    content = f.read()

# Fix touch listeners - remove passive:true since we call preventDefault
old1 = "wrap.addEventListener('touchstart', e => { seekFromEvent(e); }, { passive: true });"
new1 = "wrap.addEventListener('touchstart', e => { seekFromEvent(e); });"

old2 = "wrap.addEventListener('touchmove', e => { seekFromEvent(e); }, { passive: true });"
new2 = "wrap.addEventListener('touchmove', e => { seekFromEvent(e); });"

content = content.replace(old1, new1)
content = content.replace(old2, new2)

with open('/sessions/rcw-01kmcbdgdpgbuxhvdejqnvuo/mnt/angaduday-site/index.html', 'w') as f:
    f.write(content)
print("Fixed touch listeners")
