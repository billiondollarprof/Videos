# finds him in every frame: returns (his clean colours, how much each pixel is him 0..1). Robust Video Matting, ONNX.
import onnxruntime as ort,numpy as np
class Matte:
    def __init__(s,r=.3,th=1):
        o=ort.SessionOptions();o.intra_op_num_threads=th;o.log_severity_level=3
        s.m=ort.InferenceSession('../../../models/rvm_mobilenetv3_fp32.onnx',o,providers=['CPUExecutionProvider']);s.r=np.float32([r]);s.reset()
    def reset(s):s.h=[np.zeros((1,1,1,1),np.float32)]*4
    def __call__(s,im):
        x=im[...,::-1].transpose(2,0,1)[None].astype(np.float32)/255
        f,a,*s.h=s.m.run(None,dict(src=x,r1i=s.h[0],r2i=s.h[1],r3i=s.h[2],r4i=s.h[3],downsample_ratio=s.r))
        return f[0].transpose(1,2,0)[...,::-1],a[0,0]
