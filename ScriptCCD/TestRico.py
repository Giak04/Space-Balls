# -*- coding: utf-8 -*-

from __future__ import print_function
import sys, os
import time
from ctypes import *
import numpy as np
import matplotlib.pyplot as plt

# enumproc
cam_id = None

def py_enum_proc(c_id):
    global cam_id
    cam_id = c_id
    print('py_enum_proc() id:', cam_id)


ENUMPROC = CFUNCTYPE(None, c_int)
enum_proc = ENUMPROC(py_enum_proc)

# gxccd_get_value indexes from gxccd.h
GV_CHIP_TEMPERATURE = 0

# gxccd_get_integer_parameter indexes from gxccd.h
GIP_CHIP_W = 1
GIP_CHIP_D = 2

# gxccd_get_string_parameter indexes from gxccd.h
GSP_CAMERA_DESCRIPTION = 0

# This example loads gxccd library from the lib location.
DLL_PATH = os.path.join(os.path.abspath(os.path.dirname(sys.argv[0])), '..', 'lib', 'libgxccd.so')

EXPOSURE = 0.3


# This example does not check return values!
class Camera:
    libgxccd = CDLL(DLL_PATH)
    cam_id = None
    cam_handle = None
    w = None
    h = None

    def __init__(self):
        self.init_cdll()

    def init_cdll(self):
        # Init ctypes param types and return value to work in 64bit Python.
        self.libgxccd.gxccd_enumerate_usb.argtypes = [ENUMPROC]
        self.libgxccd.gxccd_initialize_usb.argtypes = [c_int]
        self.libgxccd.gxccd_initialize_usb.restype = c_void_p
        self.libgxccd.gxccd_release.argtypes = [c_void_p]
        self.libgxccd.gxccd_get_value.argtypes = [c_void_p, c_int, c_void_p]
        self.libgxccd.gxccd_get_integer_parameter.argtypes = [c_void_p, c_int, c_void_p]
        self.libgxccd.gxccd_get_string_parameter.argtypes = [c_void_p, c_int, c_void_p, c_size_t]
        self.libgxccd.gxccd_set_read_mode.argtypes = [c_void_p, c_int]
        self.libgxccd.gxccd_start_exposure.argtypes = [c_void_p, c_double, c_bool,
            c_int, c_int, c_int, c_int]
        self.libgxccd.gxccd_start_exposure.restype = c_int
        self.libgxccd.gxccd_image_ready.argtypes = [c_void_p, c_void_p]
        self.libgxccd.gxccd_read_image.argtypes = [c_void_p, c_void_p, c_size_t]
        self.libgxccd.gxccd_get_last_error.argtypes = [c_void_p, c_void_p, c_size_t]
        self.libgxccd.gxccd_set_binning.argtypes = [c_void_p, c_int, c_int]

    def enum_cameras(self):
        # This example uses only one camera. In case of multiple cameras
        # connected, last one enumerated is used.
        global cam_id
        self.libgxccd.gxccd_enumerate_usb(enum_proc)
        self.cam_id = cam_id

    def connect(self):
        if self.cam_id is not None:
            self.cam_handle = self.libgxccd.gxccd_initialize_usb(self.cam_id)
            self.w = self.get_integer_parameter(GIP_CHIP_W)
            self.h = self.get_integer_parameter(GIP_CHIP_D)
            desc = self.get_string_parameter(GSP_CAMERA_DESCRIPTION)
            print('Connected to camera', desc.strip(), 'with ChipW:', self.w,
                ', ChipH:', self.h)
            value = self.get_value(GV_CHIP_TEMPERATURE)
            print('Camera chip temperature:', value)

    def disconnect(self):
        if self.initialized():
            self.libgxccd.gxccd_release(self.cam_handle)

    def get_value(self, value):
        if self.initialized():
            v = c_float(-1.0)
            self.libgxccd.gxccd_get_value(self.cam_handle, value, byref(v))
            return v.value
        return -1.0

    def get_integer_parameter(self, param):
        if self.initialized():
            v = c_int(-1)
            self.libgxccd.gxccd_get_integer_parameter(self.cam_handle, param, byref(v))
            return v.value
        return -1

    def get_string_parameter(self, param):
        if self.initialized():
            buf = create_string_buffer(128)
            self.libgxccd.gxccd_get_string_parameter(self.cam_handle, param,
                buf, sizeof(buf) - 1)
            return buf.value
        return ''

    def get_image_exposure(self):
        if self.initialized():
            # create buffer for image
            p_image = create_string_buffer(self.w * self.h * 2)
            self.libgxccd.gxccd_set_read_mode(self.cam_handle, 0)
            #self.libgxccd.gxccd_set_binning(self.cam_handle, 2, 2)
            res = self.libgxccd.gxccd_start_exposure(self.cam_handle, c_double(EXPOSURE),
                c_bool(True), 0, 0, self.w, self.h)
            if res == 0:
                # wait during exposure
                time.sleep(EXPOSURE)
                while True:
                    ready = c_bool()
                    self.libgxccd.gxccd_image_ready(self.cam_handle, byref(ready))
                    if (ready.value):
                        break
                # download image
                self.libgxccd.gxccd_read_image(self.cam_handle, p_image, sizeof(p_image))
                b_image = p_image.raw
                print(p_image)
                return b_image, self.w, self.h
            else:
                p_error = create_string_buffer(2048)
                self.libgxccd.gxccd_get_last_error(self.cam_handle,
                    p_error, sizeof(p_error) -  1)
                print('get_image_exposure() error: ', p_error.value)


    def initialized(self):
        return self.cam_handle is not None


if __name__ == '__main__':
    c = Camera()
    c.enum_cameras()
    c.connect()
    Br_image, W, H = c.get_image_exposure()
    c.disconnect()

    #print(B_image)
    
    
    
    #INT_image = memoryview(B_image).cast('H')
    #C_image = int.from_bytes(B_image, "little" , signed = False)
    #print(C_image)
    #A_image = np.array(INT_image)

    #print(A_image.size)
    '''
    A_FB_image = np.frombuffer(B_image, dtype = np.int16, count = -1, offset = 0)

    M_FB_image = np.empty((0, 1536), np.int16)

    #print(A_FB_image.size)

    for i in range(1024):
        riga = np.array([])
        for j in range(1536):
            riga = np.append(riga, [A_FB_image[j+(i*1536)]])
            #print(riga, '\n riga \n')
        #print(i)        
        M_FB_image = np.r_[M_FB_image,[riga]]


    #print(M_image.size)

    plt.imshow(M_FB_image, origin = 'lower', cmap = 'Greys')
    plt.savefig('Immagine_Prova_Frombuffer.png')
    plt.show()
    '''

    print('Width: ', W, 'Height: ', H)

    with open("Dati2.bin", "wb") as f:
        f.write(Br_image)


    with open("Dati2.bin", "rb") as f:
        B_image=f.read()

    #print(B_image)

    Zeri = np.zeros(W)

    for i in range(W):
        Zeri[i] = B_image[i]-B_image[i+W]
    
    print(np.mean(Zeri))

    M_M_image = np.empty((0, W), np.int16)

    #for i in range (0, B_image.size, 2):
        #print(B_image[i]+(B_image[i+1]<<8), '\n')
    for j in range(H):
        riga = np.array([])
        for k in range (0, W*2, 2):
            riga = np.append(riga, [B_image[k+2*j*W]+(B_image[k+1+2*j*W]<<8)])

        if j<260 and j>=250 :
            print(j, ' - ', riga)
        M_M_image = np.r_[M_M_image, [riga]]

    #l'elemento [x,y] è composto da B[2*x*1536+2*y]+B[2*x*1536+2*y+1]<<8
    M_PBP_image = np.zeros((H,W), dtype=np.uint16)
    for x in range(H):
        for y in range(W):
            M_PBP_image[x,y] = np.uint16(B_image[2*x*W+2*y]+(B_image[2*x*W+2*y+1]<<8))

    


    plt.imshow(M_M_image, origin = 'lower', cmap = 'Greys')
    plt.colorbar()
    plt.savefig('Immagine_Prova_Manuale.png')
    plt.show()

    plt.imshow(M_PBP_image, origin = 'lower', cmap = 'Greys')
    plt.colorbar()
    plt.savefig('Immagine_Prova_PixelByPixel.png')
    plt.show()

    
    print(np.mean(M_M_image-M_PBP_image))


'''
Provare a ricostruire la matrice senza dargli limiti predefiniti, aggiungendo finchè ha valori

Controllare accuratamente la conversione (forse farla manualmente), provare a fare np.frombuffer

Controllare se abbiamo invertito le dimensioni (1536x1024 invece che 1024x1536)

Se il problema persiste, potrebbe essere un problema di acquisizione dati, altrimenti vuol dire che era un problema di traduzione

Aggiungere sidebar con il range adatto.

Provare a salvare anche in .fits

Cercare una buona scala cromatica (cmap = 'black', credo, lasciarla in scala lineare)
'''




