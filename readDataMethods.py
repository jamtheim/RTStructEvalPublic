# Modules needed for this class
# Modules needed for this class
import os
import numpy as np
import time
import SimpleITK as sitk 
from dcmrtstruct2nii import dcmrtstruct2nii, list_rt_structs
import matplotlib.pyplot as plt


class readDataMethodsClass:
    """
    Class describing functions needed for reading Nifti data
    """

    def __init__ (self):
        """
        Init function
        """
        pass
    
      
    def getNiftiFileName(self, structName, option):
        """
        Get corresponding file names for pre-genereated Nifti files.
        Option is Clinical or AI structures
        Input: RT structure
        Output: File name for the corresponding Nifti file. 

        TODO: If vendor has different name standard we could read the corresponding name from a 
        predefined translation database. 
        """
        assert isinstance(structName, str), "Input must be string" 
        # Option dependance
        if option == 'Clinical':
            NiftiFileName = self.convertNiftiFileName(structName, 'mask_', '.nii.gz')
        if option == 'AI':
            NiftiFileName = self.convertNiftiFileName(structName, 'mask_', '.nii.gz')
        # Return determined file name
        return NiftiFileName
        

    def convertNiftiFileName(self, structName, prefix, suffix): 
        """
        Nifti output file names does not always correspond to the structure name
        as some characters are removed and some character changed to something else.
        Some characters are removed, and some is replaced with a '-' sign, rules defined below.
        This is actually due to dcmrtstruct2nii and we need to take care of that. 
        """   
        assert isinstance(structName, str), "Input must be string"    
        assert isinstance(suffix, str), "Input must be string"   
        # Note \ (escape character)
        removeChar = ['[', ']', '(', ')', '+', '.', '?', ':', '/', '\\', ',', '¨','%']
        replaceChar = [' ']
        changeChar = ['å','ä','ö','Å','Ä','Ö']
        changeCharToThis = ['a','a','o','A','A','O']

        # Assign ROI name to new variable for adaption
        structNameAdapted = structName
        # Loop through all characters for removal
        for remove in removeChar:
            # If the character exist in the name remove it
            if remove in structNameAdapted:
                structNameAdapted = structNameAdapted.replace(
                    remove, '')
        # Loop through all characters that need to be replaced
        for replace in replaceChar:
            if replace in structNameAdapted:
                structNameAdapted = structNameAdapted.replace(
                    replace, '-')
        # Loop through all characters that need to be changed
        for index, change in enumerate(changeChar):
            if change in structNameAdapted:
                structNameAdapted = structNameAdapted.replace(
                    change, changeCharToThis[index])
        # Put togeter prefix, name and suffix
        NiftiFileName = prefix + structNameAdapted + suffix
        # Return data 
        return NiftiFileName


    def readNiftiFile(self,filePath): 
        """
        Read 3D Nifti files to numpy array.
        Get image resolution in image.
        input: file path for Nifti file
        output: image data in Numpy format and resolution in tuple format
        """
        assert isinstance(filePath, str), "Input must be string"
        # Read the .nii image containing the volume using SimpleITK.
        # By using SimpleITK image orientation in the numpy array gets correctly outputted. 
        sitk_imageData = sitk.ReadImage(filePath)
        # and access the numpy array from the sitk object
        imageData = sitk.GetArrayFromImage(sitk_imageData)
        # get pixelSpacing in image from the sitk object
        pixelSpacing = sitk_imageData.GetSpacing()
        # Input assertion to make sure 3D image
        assert len(imageData.shape) == 3, "dim should be 3"
        # Reorder so slices in the 3D stack will be in the last dimension
        imageData = np.transpose(imageData, (1,2,0))
        # Show middle image slice for the image volume
        # plt.imshow(imageData[:,:,np.int(np.floor(imageData.shape[2]/2))])
        # plt.show()
        # Return imagedata and pixel spacing
        return imageData, pixelSpacing

