from PIL import Image
names = ['1-left-trio', '2-middle-duo', '3-right-one']
m = Image.new('RGB', (3 * 360 + 12, 480), (255, 255, 255))
for i, n in enumerate(names):
    m.paste(Image.open(f'cover-{n}.png').resize((360, 480)), (i * 366, 0))
m.save('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/covers.jpg')
