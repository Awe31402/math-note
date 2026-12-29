import cv2,sys
v,out=sys.argv[1],sys.argv[2]
c=cv2.VideoCapture(v)
for s in sys.argv[3:]:
    c.set(cv2.CAP_PROP_POS_MSEC,int(s)*1000); ok,f=c.read()
    if ok: cv2.imwrite(f"{out}/{s}.jpg",f)
    print(s,ok)
