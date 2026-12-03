import re

with open('/sessions/rcw-01kmcbdgdpgbuxhvdejqnvuo/mnt/angaduday-site/index.html', 'r') as f:
    content = f.read()

old = '''  // Click / drag waveform to seek
  function seekFromEvent(e) {
    const rect = wrap.getBoundingClientRect();
    const x = e.touches ? e.touches[0].clientX : e.clientX;
    const ratio = Math.min(Math.max((x - rect.left) / rect.width, 0), 1);'''

new = '''  // Click / drag waveform to seek
  const wfCanvas = card._wfCanvas || wrap.querySelector('canvas');
  function seekFromEvent(e) {
    e.preventDefault();
    e.stopPropagation();
    const rect = wfCanvas.getBoundingClientRect();
    const x = e.touches ? e.touches[0].clientX : e.clientX;
    const ratio = Math.min(Math.max((x - rect.left) / rect.width, 0), 1);'''

if old in content:
    content = content.replace(old, new)
    with open('/sessions/rcw-01kmcbdgdpgbuxhvdejqnvuo/mnt/angaduday-site/index.html', 'w') as f:
        f.write(content)
    print("Fixed: now using canvas rect + stopPropagation")
else:
    print("ERROR: could not find old seek block")
