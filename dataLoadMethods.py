# Modules needed for this class
import pydicom
import os
import pandas as pd
import multiprocessing
from joblib import Parallel, delayed
import numpy as np
from dcmrtstruct2nii import dcmrtstruct2nii, list_rt_structs
import matplotlib.pyplot as plt 
import SimpleITK as sitk 

class dataLoadMethodsClass:
    """
    Class describing functions for loading and parsing DICOM RT struct data
    """

    def __init__ (self):
        """
        Init function
        """
        pass

    
    def getPatName(self, RTStructFilePath): 
        """
        Get patient name from RT structure
        input: file path
        output: patient name
        """
        assert isinstance(RTStructFilePath, str), "Input must be string"
        # Read file
        RTStruct = pydicom.dcmread(RTStructFilePath)
        # Get reviewer RS ID
        patName = str(RTStruct[0x0010,0x0010].value)
        # Return RSID
        return patName


    def createDir(self, dirPath):
        """
        Create directory if it is not existing.
        The needed subdirectories are also created in this process.
        input: A directory path
        output: Same dir path as input
        """
        assert isinstance(dirPath, str), "Input must be string"
        if not os.path.exists(dirPath):
            os.makedirs(dirPath)
        return dirPath


    def deleteFile(self, filePath):
        """
        Remove a file if it is already existing.
        Use this to make sure a result file only contains the current results. 
        Older results are thereby removed. 
        input: A file path
        output: Same filePath as input
        """
        assert isinstance(filePath, str), "Input must be string"
        if os.path.exists(filePath):
            os.remove(filePath)
            print('Deteleted exising file ' + filePath)
        return filePath


    def getOncRSID(self, RTStructFilePath): 
        """
        Get signing oncologist RSID from RT struct
        input: file path
        output RSID of oncologist
        """
        assert isinstance(RTStructFilePath, str), "Input must be string"
        # Read file
        RTStruct = pydicom.dcmread(RTStructFilePath)
        # Get reviewer RS ID
        oncRSID = str(RTStruct[(0x300e, 0x0008)].value)
        # Return RSID
        return oncRSID


    def getNumberOfFiles(self, path):
        """
        Search a given path for number of files in it
        Input: Path to the DICOM directory
        Output: Number of files in the folder
        """
        assert isinstance(path, str), "Input must be string"
        files = os.listdir(path)
        nrFiles = len(files)
        return nrFiles


    def getRTStructFilePath(self, path):
        """
        Search a given path for the RT structure file
        Input: Path to the DICOM directory
        Return: Full path of the RT structure file
        """
        assert isinstance(path, str), "Input must be string"
        files = os.listdir(path)
        assert len(files) == 1, "More than one RT structure file existing"
        # Create full path
        RTStructFilePath = os.path.join(path, files[0])
        return RTStructFilePath


    def exportRTStructList(self, RTStructFilePath, CTDirPath, outputFolder, patName, fileName): 
        """
        Export RT structure list to CSV file
        input: RT struct file path, CT directory path, output folder path, patient name, CSV file name
        output: A new row in a CSV file
        """
        # Get DICOM RT structure list
        RTStructList = list_rt_structs(RTStructFilePath)
        # Sort list ascending order
        RTStructList.sort()
        # Print list
        print(RTStructList)
        # Export the structure list as CSV file (append mode)
        df = pd.DataFrame(columns = [[patName] + RTStructList])
        df.to_csv(os.path.join(outputFolder, fileName), mode='a', index=False)


    def exportRTStructData(self, RTStructFilePath, CTFilePath, outputFolder, patientName): 
        """
        Export RT structure data to Nifti files. One mask creates one Nifti file output. 
        input: RTStruct file path, CT folder filepath, output folder, patient name.
        output: One binary 3D Nifti file for each existing RT structure.
        """
         # Construct logfile path
        logfilePath = os.path.join(outputFolder, 'logExtractToNiftiError.txt')
        # Greate folder pat for each patient 
        outputFolderPat = os.path.join(outputFolder,patientName)
        # Get struct list
        RTStructList = list_rt_structs(RTStructFilePath)
        # Sort list ascending order
        RTStructList.sort()
        # Define extraction loop to use in parallell
        def extractStructData(structNr, currStruct):
            # Extract the structure and convert to Nifti
            # We do not want convert_original_dicom=True for all structures as this will add a lot of time. 
            # Do this only for BODY as this structure is always present. 
            try:
                if currStruct == 'BODY' or currStruct == 'BODY1':
                    print('Extracting ' + str(currStruct))
                    dcmrtstruct2nii(RTStructFilePath, CTFilePath, outputFolderPat, structures=currStruct, gzip=True, mask_background_value=0, mask_foreground_value=1, convert_original_dicom=True)
                else:
                    print('Extracting ' + str(currStruct))
                    dcmrtstruct2nii(RTStructFilePath, CTFilePath, outputFolderPat, structures=currStruct, gzip=True, mask_background_value=0, mask_foreground_value=1, convert_original_dicom=False)
            except:
                print("Exception when extracting " + currStruct + ' to Nifti file ' + RTStructFilePath)
                 # Print error to log file
                f = open(logfilePath, 'a')
                f.write("Exception when extracting " + currStruct + ' to Nifti file ' + "\n")
                f.write(RTStructFilePath + "\n")
                f.write("\n")
                f.close()

        # Get number of CPU threads available
        nrCPU = multiprocessing.cpu_count()
        # nrCPU = 1
        # Init parallell job and loop over all structures in parallell. CPU will be utalized to the maximum. 
        Parallel(n_jobs=nrCPU, verbose=10)(delayed(extractStructData)(structNr, currStruct) for structNr, currStruct in enumerate(RTStructList))


    def exportRTStructAllPat(self, dataDir, DataDirOutPath, CTDirName, RTStructBase, RTStructDirName, RTStructListFileName, optionListDataExport, optionStructDataExport): 
        """
        Loop over all patient directories in the dataDir and export CSV list of RT structures and Nifti data
        input: data dir to loop patients in, output data dir, name of CT folder, name of RT struct base folder, 
        name of RT struct folder, file name for output list, options...
        """
        # Get listed directory only existing in the patient data folder
        directories = [d for d in os.listdir(dataDir) if os.path.isdir(os.path.join(dataDir, d))]
        if optionListDataExport:
            # Remove current structure list if it is existing, so old results are deleted.
            _ = self.deleteFile(os.path.join(DataDirOutPath, RTStructListFileName))
            _ = self.deleteFile(os.path.join(DataDirOutPath, RTStructListFileName[:-4],'_count.csv'))
        # Loop over directories
        for dir in directories:
            # Get patient name from directory name
            patientName = str(dir)
            # Print patient name
            print(patientName)
            # Create CT folderpath
            CTDirPath = os.path.join(dataDir, dir, CTDirName)
            # Create RTStruct folderpath 
            RTStructDirPath = os.path.join(dataDir, dir, RTStructBase, RTStructDirName)
            
            # Results from every patient might not exist for all AI models
            # Therefore do try/except block
            try:
                # Assert only one RT structure file in folderpath
                assert self.getNumberOfFiles(RTStructDirPath) == 1, "More than one RT structure file existing"
                # Get the full path of the one and only RT structure file 
                RTStructFilePath = self.getRTStructFilePath(RTStructDirPath)
                # Do depending on enabled options
                if optionListDataExport:
                    # Export the structure list for the current patient to CSV file 
                    self.exportRTStructList(RTStructFilePath, CTDirPath, DataDirOutPath, patientName, RTStructListFileName) 
                if optionStructDataExport:
                    # Export the RT structure data for the current patient to Nifti files 
                    self.exportRTStructData(RTStructFilePath, CTDirPath, DataDirOutPath, patientName)     
            except: 
                pass

    def getStructureCount(self,DirOutClinical,RTStructListFileName): 
        # To count the occorencies of each structure   
        import pandas as pd
        import os
        from collections import Counter

        def open_csv():
            file = os.path.join(DirOutClinical,RTStructListFileName)#''.join(anatomy + name + type_data + '.csv'))
            data = pd.read_csv(file, header=None, sep='\t')
            data = data[0].str.split(',', expand=True)
            data_list = []
            for row_data in data:
                for col_data in data[row_data]:
                    data_list.append(col_data)
            return data_list

        def remove_uneccessaryOAR(data):
            sorted_data = []
            for item in data:
                if item != None and item[0:2] not in prefix2 and item[0:3] not in prefix3 and item[0:4] not in prefix4 and item[0:5] not in prefix5:
                    sorted_data.append(item)
            return sorted_data

        def write_file(dataCSV):
            count = Counter(dataCSV)
            count_organs = []
            count_count = []
            for item in count:
                count_organs.append(item)
                count_count.append(count[item])
            
            file_output = os.path.join(DirOutClinical,RTStructListFileName[:-4] + '_count.csv')
            if os.path.isfile(file_output):
                    os.remove(file_output)
            writeData = [count_organs,count_count]
            df = pd.DataFrame(data=writeData)
            df.to_csv(file_output, mode='a', index=False, header=False)  
            print(file_output)

        # Set all prefix of structures to ignore
        prefix2 = ['X_','Y_','Z_','Z-','y_']
        prefix3 = ['GTV','gtv','CTV','ctv','PTV','ptv','PRV','prv','RTV','opt','OPT','arm','tot','DSP','SeS','Pat','ART','ref']
        prefix4 = ['HELP','help','Help','Dose','ring','dens','ZPRV','axel']
        prefix5 = ['Couch','VCouc','Avoid','Match','bolus','artef','Artef','Artif','artif','axlar','nacke']

        # Open data, count and write new file
        data = open_csv()
        data = remove_uneccessaryOAR(data)
        write_file(data)