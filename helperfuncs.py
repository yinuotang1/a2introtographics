import numpy as np
from PIL import Image
from IPython.display import display
from ipywidgets import interact
import matplotlib
from matplotlib import pyplot as plt
import os

OUTPUT_DIR = os.path.join(".", "outputs");


def loadToFloat(path):
    """
    Load an image and convert it to a numpy float array
    @param path:
    @return:
    """
    # Load image
    pil_img = Image.open(path);
    # Convert it to a numpy array and divide by 255
    return np.array(pil_img) / 255.0

def saveImageNamed(im, name):
    """
    saves an image to the output directory with the given name
    @param name:
    @return: path the image was saved to
    @param im: numpy array, make sure it is in uint8 format!
    """
    out_path = os.path.join(OUTPUT_DIR,name);
    saveImageToPath(im, out_path);
    return out_path;

def saveImageToPath(im, path):
    """
    saves an image to the output directory with the given name
    @param name:
    @return: path the image was saved to
    @param im: numpy array, make sure it is in uint8 format!
    """
    if(len(im.shape)==3 and im.shape[2]==4):
        pil=Image.fromarray(im.astype(np.uint8), 'RGBA')
    else:
        pil = Image.fromarray(im.astype(np.uint8));
    print("Saving to {}".format(path));
    pil.save(path);



def showIm(im, show=True):
    """
    Display a single numpy array as an image.
    @param show: whether to call plt.show()
    @param im: numpy array
    """
    plt.imshow(im);
    plt.axis("off")
    if(show):
        plt.show()



def showIms(ims, arrangement=None):
    """
    Display a list of numpy arrays as images
    @return: returns the return values from plt.subplots
    @param ims: a list of numpy arrays
    @param arrangement: array with [nrows, ncolumns] arrangement
    """
    if(arrangement is None):
        arrangement = [1, len(ims)]
    fig, axs = plt.subplots(*arrangement)

    for i in range(len(ims)):
        axs[i].imshow(ims[i])
        axs[i].set_axis_off()
    return fig, axs