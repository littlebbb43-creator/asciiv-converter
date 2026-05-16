import cv2
import numpy as np

chars = "@%#*+=-:. "

video = cv2.VideoCapture("input/test.mp4")

fps = int(video.get(cv2.CAP_PROP_FPS))
width = 120

frames=[]

while True:
    ret, frame = video.read()

    if not ret:
        break

    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)

    h,w=gray.shape

    aspect=0.5
    new_h=int(h/w*width*aspect)

    gray=cv2.resize(
        gray,
        (width,new_h)
    )

    result=[]

    for row in gray:

        line=""

        for pixel in row:

            idx=int(pixel/255*(len(chars)-1))

            line+=chars[idx]

        result.append(line)

    text="\n".join(result)

    img=np.zeros(
        (new_h*12,width*8),
        dtype=np.uint8
    )

    y=12

    for line in result:

        cv2.putText(
            img,
            line,
            (0,y),
            cv2.FONT_HERSHEY_PLAIN,
            0.8,
            255,
            1
        )

        y+=12

    frames.append(img)

video.release()

out=cv2.VideoWriter(
    "output/ascii.mp4",
    cv2.VideoWriter_fourcc(*'mp4v'),
    fps,
    (frames[0].shape[1],
    frames[0].shape[0]),
    False
)

for f in frames:

    out.write(f)

out.release()

print("完成")
