from rich.console import Console

console = Console(highlight=False)


orange = [255, 165, 0]
white = [255, 255, 255]
print(orange)
# print("green-channel" orange[0])
print(len(orange))

for channel in orange:
    print(channel)


x = 0

for c in orange:
    x = x + 1
    print(x)
    print("brightness of orange is:")
    
    
    
for c in white:
    x = x + c
    print(x) 
    print("brightness of white is:")
    # or print(sum(white))
    
teal = [0, 128, 128]
r, g, b = teal
style = f"rgb({r}, {g}, {b})"
print(style)
console.log("I am teal", style=style)

console.print("orange", style="rgb(255,167,0)")

def printInColor(message, color):
    r, g, b = color
    style = f"rgb({r}, {g}, {b})"
    console.log(message, style=style)


printInColor("Hi, I'm orange", orange)
printInColor("Hi, I'm white", white)
printInColor("Hi, I'm teal", teal)


def dim(color):
    dimmed = []
    for channel in color:
        dimmed.append(channel // 2)
    return dimmed


show("dim orange", dim(orange))
show("dim teal", dim(teal))


def lighten(color):
    lighter = []
    for channel in color:
        lighter.append((channel + 255) // 2)
    return lighter


show("lighten orange", lighten(orange))
show("lighten teal", lighten(teal))


def invert(color):
    inverted = []
    for channel in color:
        inverted.append(255 - channel)
    return inverted


show("invert orange", invert(orange))
show("invert teal", invert(teal))


# dim orange [127, 82, 0]
# dim teal [0, 64, 64]
# lighten orange [255, 210, 127]
# lighten teal [127, 191, 191]
# invert orange [0, 90, 255]
# invert teal [255, 127, 127]


# const orange = [255, 165, 0]
# const inverted = orange.map((c) => 255 - c)

orange = [255, 165, 0]

from_ai = [255 - c for c in orange]
print(invert(orange) == from_ai)

# or

orange = [255, 165, 0]
inverted = list(map(lambda c: 255 - c, orange))

print(inverted)  # [0, 90, 255]


def mute(color):
    muted = []
    for channel in color:
        muted.append(round(channel + 128) / 2))
    return muted


orange [255, 165, 0]
teal [0, 128, 128]
gold [255, 215, 0]


print(mute(orange))
print(mute(teal))   
print(mute(gold))
