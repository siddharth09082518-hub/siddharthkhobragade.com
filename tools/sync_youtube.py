"""Add new public videos from the Mind is Everything YouTube channel to _src/videos.json.
Runs daily in GitHub Actions (see .github/workflows/youtube-sync.yml). Uses the channel's public RSS feed."""
import json, urllib.request, xml.etree.ElementTree as ET
FEED = 'https://www.youtube.com/feeds/videos.xml?channel_id=UCk6VOlOoOu8FLUIPvDp2cVA'
NS = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015'}
p = '_src/videos.json'
data = json.load(open(p, encoding='utf-8'))
have = {v[0] for v in data['videos']}
root = ET.fromstring(urllib.request.urlopen(urllib.request.Request(FEED, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read())
new = []
for e in root.findall('a:entry', NS):  # newest first
    vid = e.find('yt:videoId', NS).text
    title = e.find('a:title', NS).text.strip()
    if vid in have: continue
    new.append([vid, title, 'short' if '#short' in title.lower() else 'long'])
if new:
    data['videos'] = new + data['videos']
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('new videos:', len(new))
