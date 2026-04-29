# Modules needed for this class
import numpy as np
import os
import pandas as pd
import random
import matplotlib.pyplot as plt
from dcmrtstruct2nii import dcmrtstruct2nii, list_rt_structs
import surface_distance 
# https://github.com/deepmind/surface-distance, change line 102 in site package file, missnig a #, and remove "T_O_D_O". 
from dataLoadMethods import dataLoadMethodsClass
from readDataMethods import readDataMethodsClass
from commonConfig import commonConfigClass
import scipy.ndimage as ndi


class evalMethodsClass:
    
    """
    Class describing how evaluation is perfored for patients and structures 
    """

    def __init__ (self):
            """
            Init function
            """
            pass


    def getBinaryArrayCoM(self, arrayIn):
        """
        Get the coordinates for the center of mass of the binary segmentation stack.
        Data in the binary stack is correctly oriented, beasure it is read with simpleITK in the method. 
        If using nibabel, rotation of 90 degrees will occur. Output is given as row, column.
        """
        # QA - make sure incoming array is containing only binary data
        assert arrayIn.size == np.count_nonzero((arrayIn==0) | (arrayIn==1))
        # Detect center of mass of the 3D array 
        # Output is row, column, slice with respect to input (not real world orientation as array can be flipped)
        rowCoM,columnCoM,sliceCoM = ndi.center_of_mass(arrayIn) 
        # Get rounded integers as numbers out
        rowCoM = int(round(rowCoM))
        columnCoM = int(round(columnCoM))
        sliceCoM  = int(round(sliceCoM))
        # Return data 
        return rowCoM,columnCoM,sliceCoM


    def checkLeftRight(self, pathFileClinical, pathFileAI, currStruct):
        """
        Check if image data is oriented to the left or right in the image if the file name contains
        either _L or _R. This is performed with center of mass detection of existing image signal. 
        Coordinates are then compared to the center of the image volume to determine left or right.
        This is used as a quality assurance step of the data. 
        """                       
        # Initialize classes for reading data 
        readData = readDataMethodsClass()
        # Detect L or R in the structure name and define variable side 
        if '_L' in currStruct: 
            nameSide = 'Left'
        if '_R' in currStruct: 
            nameSide = 'Right'

        def offCenterCalc(columns_ref, column_point):
            """
            Calculate in integer % how far off center the CoM point are in LR direction (columns)
            Imagine a measure of how far out the CoM point are from the central line in the image
            """
            offCenterMeasure = abs(int(100 * (column_point-columns_ref/2) / (columns_ref/2)))
            return offCenterMeasure

        # Read data and get pixel spacing
        # Ground truth = Clinical data, Prediction = AI
        # Perform in try/except block as some Nifti data might not exist even
        # if the structure exist in the list used to call on the files
        try: 
            [GT, pixelSpacingGT] = readData.readNiftiFile(pathFileClinical) 
            [Pred, pixelSpacingPred] = readData.readNiftiFile(pathFileAI)
            # Put message here to be able to be interupted by try
            print("Checking L/R image correctness for " + str(currStruct))
            # Get size and center of mass for GT and Prediction
            rowCoM_GT, columnCoM_GT, sliceCoM_GT = self.getBinaryArrayCoM(GT)
            rows_GT, columns_GT, slices_GT = GT.shape
            rowCoM_Pred, columnCoM_Pred, sliceCoM_Pred = self.getBinaryArrayCoM(Pred)
            rows_Pred, columns_Pred, slices_Pred = Pred.shape
            
            # Check if GT CoM image data is left or right from image center 
            # Remember _L and _R is from patient perspective, turned around in the images. 
            # Check conditions below! 
            if columnCoM_GT > int(round(columns_GT/2)):
                imgSideGT = 'Left'
            if columnCoM_GT <= int(round(columns_GT/2)):
                imgSideGT = 'Right'
            if nameSide != imgSideGT: 
                errorFlagGT = 1
            else: 
                errorFlagGT = 0
            # Calculate off center measure from middle for GT
            offCenterGT = offCenterCalc(columns_GT, columnCoM_GT)

            # Check for prediction 
            if columnCoM_Pred > int(round(columns_Pred/2)):
                imgSidePred = 'Left'
            if columnCoM_Pred <= int(round(columns_Pred/2)):
                imgSidePred = 'Right'
            if nameSide != imgSidePred: 
                errorFlagPred = 1
            else: 
                errorFlagPred = 0

            # Calculate off center measure from middle for prediction
            offCenterPred = offCenterCalc(columns_Pred, columnCoM_Pred)
            # Sum flags up
            errorFlagSum = errorFlagGT + errorFlagPred
            # Take action depending on flag value
            if errorFlagSum==0: 
                print('All Good! GT and Pred correctly off center by ' + str(offCenterGT) + ' and ' + str(offCenterPred) + ' %')
            else: 
                print("Either GT or prediction has it's data flipped L/R")
                input("Press Enter to continue...")

        except:
            pass


    def writeResultsToFile(self, currStruct, resultData, filePath): 
        """
        Export quantitative result for structure to CSV file
        input: quantitative result data, directory path, CSV file name
        output: A new row in a CSV file
        """
        # Export the results for the structure in a CSV file (append mode)
        # Write header only if file have not been created (header will only be written once then)
        if os.path.isfile(filePath):
             pass
        else:
             headerData = {'Structure': [], 'Dice': [], 'Hausdorff 95% (Robust)': [], 'AvgSurfaceDist': [], 'AvgSurfaceDist_GTtoPred': [], 'AvgSurfaceDist_PredtoGT': [], 'SurfaceDiceTolerance': [], 'SurfaceOverlapTolerance': [], 'SurfaceOverlapTolerance_GTtoPred': [], 'SurfaceOverlapTolerance_PredtoGT': [], 'volumeGT': [], 'volumePred': [], 'volumeGT_cut': [], 'volumePred_cut': [] }
             df = pd.DataFrame(data=headerData)
             df.to_csv(filePath, mode='a', index=False)
    
        # Write the data in append mode
        writeData = [[currStruct, resultData.Dice, resultData.Hausdorff95, resultData.avgSurfDist, resultData.avgSurfDist_GTtoPred, resultData.avgSurfDist_PredtoGT, resultData.surfDiceTol, resultData.surfOverlapTol, resultData.surfOverlapTol_GTtoPred, resultData.surfOverlapTol_PredtoGT, resultData.volumeGT, resultData.volumePred, resultData.volumeGT_cut, resultData.volumePred_cut]]
        df = pd.DataFrame(data=writeData)
        df.to_csv(filePath, mode='a', index=False, header=False)    


    def getcurrStruct(self, currStruct, Cstandard, Calt1, Calt2, Calt3, AI_names):
        # Changes the names from the GT names to AI names for the correct niftyfile to be opened
        i = []
        # Debug
        #if currStruct == 'FemoralHead_R':
        #    print('test')
        # If clinical standard, else if clinical alternative 1,2 or 3
        if currStruct in Cstandard:         
            i = Cstandard.index(currStruct)
        else:
            if currStruct in Calt1:         
                i = Calt1.index(currStruct)
            elif currStruct in Calt2:
                i = Calt2.index(currStruct)
            elif currStruct in Calt3:
                i = Calt3.index(currStruct)
        # I.e. if in Clinical standard or alternative list        
        if i:
            currStruct_GT = currStruct   
            currStruct = Cstandard[i]
            # If in AI-list 
            if AI_names[i]:
                currStruct_AI = AI_names[i]
            else:
                currStruct_AI = currStruct
        else:                   # i.e. BODY, HELP etc.
            currStruct_GT = currStruct   
            currStruct_AI = currStruct

        return currStruct,currStruct_GT,currStruct_AI


    def evaluateAllPatAllStructures(self, dataDirDICOMClinical, RTStructBase, RTStructDirName, QuantResultsDirName, dataDirNiftiClinical, dataDirNiftiAI, baseFileName, codePath, flagAI): 
        """
        Loop over all patients in the original clinical DICOM data and get the structures for each patient. 
        Each structure has a pre created Nifti file whos file name must be determined as it is not known yet.
        The data from these Nifti files are used to caluclate quatitative segmenation quality metrics. 
        Loop over the structures and calculate quantitative metrics for each structure with respect to the 
        corresponding AI generated structure. 
        input: Dicom dir for the clinical DICOM data, RT struct base folder name
        RT struct directory name for clinical data, dir name of result folder, 
        data directory for clinical Nifti data, data directory for AI Nifti data, base file name, AI method flag.
        output: Patient specific CSV files with quantitative measures for each it its structure
        """
        assert isinstance(flagAI, str), "Input must be string"
        # Initialize classes
        data = dataLoadMethodsClass()
        readData = readDataMethodsClass()
        conf = commonConfigClass() 
        # Get list of clinical standard names, alternative names and AI1 and AI2 names
        KeyNamesFileDir = codePath
        f = open(os.path.join(KeyNamesFileDir, 'KeyNames.csv'),'r')
        key_names = [[str(num) for num in line.split(';')] for line in f]
        f.close()
        Cstandard, Calt1, Calt2, Calt3, AI1_names, AI2_names, AI1_adapted_names, AI2_adapted_names = key_names # Defined one per row in CSV file, edit this file only with Excel. 
        
        # Decide which AI names to use
        if flagAI == 'AI1':
            AI_names = AI1_names
        elif flagAI == 'AI2':
            AI_names = AI2_names
        elif flagAI == 'AI1_adapted':
            AI_names = AI1_adapted_names
        elif flagAI == 'AI2_adapted':
            AI_names = AI2_adapted_names

        # Get list of directories only existing in the dataDirDICOMClinical data folder
        directories = [d for d in os.listdir(dataDirDICOMClinical) if os.path.isdir(os.path.join(dataDirDICOMClinical, d))]
        # Loop over directories
        for dir in directories:
            # The log of all structures 
            currStruct_all = []
            # Get patient name from directory name
            patientName = str(dir)
            # Debug
            #if patientName != 'Pat034':
            #    continue
            print('Exporting structure results for ' + patientName)
            # Set patient dependent name for writing the strucure results to
            fileName = patientName + '_' + baseFileName
            # Remove old results file if it is existing
            _ = data.deleteFile(os.path.join(dataDirNiftiClinical, QuantResultsDirName, fileName))
            # Get the Clinical RT structure directory path 
            RTStructDirPath = os.path.join(dataDirDICOMClinical, dir, RTStructBase, RTStructDirName)
            # Assert only one RT structure file in folderpath
            assert data.getNumberOfFiles(RTStructDirPath) == 1, "More than one RT structure file existing"
            # Get the full path of the one and only RT structure file 
            RTStructFilePath = data.getRTStructFilePath(RTStructDirPath)
            # Read structure list
            RTStructList = list_rt_structs(RTStructFilePath)
            # Sort list ascending order
            RTStructList.sort()
            # Get corresponding Nifti file names for each of the 
            # structures in the list and calculate metrics for that structure with respect to the AI structure
            # If vendor names are very different from clinical files it can be infused in the funcion below
            for structNr, currStruct in enumerate(RTStructList): 
                # Debug for _L and _R structures only
                #LR_matches = ["_L", "_R"]
                #if not (any(currStruct.endswith(x) for x in LR_matches)):
                #    continue
                print('Analyzing structure ' + currStruct)
                # Change name for clinical str and AI in case of deviations, only used when reading file, otherwise name currStruct is used
                [currStruct,currStruct_GT,currStruct_AI] = self.getcurrStruct(currStruct,Cstandard,Calt1,Calt2,Calt3,AI_names)
                # To check if structure already has been analysed
                if currStruct in currStruct_all:
                    currStruct=currStruct_GT
                # Set file names for clinical and AI structure
                fileNameStructClinical = readData.getNiftiFileName(currStruct_GT, 'Clinical') #Clinical data       
                fileNameStructAI = readData.getNiftiFileName(currStruct_AI, 'AI') #AI generated data'
                # Set full file paths for above file names 
                pathStructClinical = os.path.join(dataDirNiftiClinical, dir, fileNameStructClinical)  
                pathStructAI = os.path.join(dataDirNiftiAI, dir, fileNameStructAI)   
                # Make sure the quantitative result directory exists
                QuantResultsDirPath = data.createDir(os.path.join(dataDirNiftiClinical, QuantResultsDirName))
                # Set results file path
                resultsQuantFilePath = os.path.join(dataDirNiftiClinical, QuantResultsDirPath, fileName)
                # Calculate metrics and output any discovered errors to the quantative results dir
                resultsQuant = self.calcMetrics(pathStructClinical, pathStructAI, QuantResultsDirPath, currStruct, flagAI)
                # Write results to patient specific CSV file
                self.writeResultsToFile(currStruct, resultsQuant, resultsQuantFilePath)  
                # Logs all the structures from this patient
                currStruct_all.append(currStruct)        
                # Check if notation Left/Right in the structure name seem to be correct with respect to image data
                # If not correct, the program will pause. 
                LR_matches = ["_L", "_R"]
                if (any(currStruct.endswith(x) for x in LR_matches)):
                    self.checkLeftRight(pathStructClinical, pathStructAI, currStruct)


    def randomDistortImage(self, imageIn, nrVox): 
        """
        Assign random binary values for a number of voxels.
        Used to distort structure for test purposes. 
        This is not used in production environment, only for test. 
        """
        assert len(imageIn.shape) == 3, "dim should be 3"
        # Loop through the number of times defined in nrVox
        for i in range(0, int(nrVox)): 
            # Get random index from 3D matrix 
            rowIndex = random.randint(0, imageIn.shape[0]-1)
            colIndex = random.randint(0, imageIn.shape[1]-1)
            sliceIndex = random.randint(0, imageIn.shape[2]-1)
            # If voxel value=1 (=within current structure)
            if imageIn[(rowIndex,colIndex,sliceIndex)] == 1: 
                # Set that voxel to a random binary value 
                randInt = random.randint(0, 1)
                imageIn[(rowIndex,colIndex,sliceIndex)] = randInt
        return imageIn
    

    def guidelines_differ(self,GT,Pred):
        # If the current structure has different guidelines in delineation tha the AI (cran/caud), then cut the matrix such that only parts according to GT remains.
        # Get size of matrix (GTsize = Predsize)
        sizeX = len(GT)
        sizeY = len(GT[0])
        sizeZ = len(GT[0][0])
        # Cut GT and Pred
        GT_true= np.where(GT==True)             # GT_true[2] = GT[:,:,i] i.e. z-axis
        index_start = np.amin(GT_true[2], axis=0)           # min z
        index_stop = np.amax(GT_true[2], axis=0)            # max z

        Pred_Eval = np.zeros((sizeX,sizeY,sizeZ),dtype = bool)  
        for i in range(0,sizeX):     
            for j in range(0,sizeY):
                for k in range(0,sizeZ):
                    if k < int(index_start) or k > int(index_stop):                # Before and after index of GT TRUE, set PRED to FALSE (i.e. crop)
                        Pred_Eval[i,j,k] = False 
                    else:
                        Pred_Eval[i,j,k] = Pred[i,j,k]                      # Otherwise, keep as before
    
        return GT, Pred_Eval
    

    def calcNiftiVolume(self, array, pixelSpacing):
        """
        Calculate volume of array originating from reading a Nifti volume
        """
        # Cast as int8
        array = array.astype(np.int8)
        # Assert binary mask
        assert isinstance(array, np.ndarray), "Input must be numpy array"
        assert len(array.shape) == 3, "Mask must be 3D"
        # assert mask.shape[0] == mask.shape[1], "Mask must be square"
        assert array.max() == 1 or array.sum() == 0, "Mask must be binary"
        assert array.min() == 0, "Mask must be binary"
        # Calculate sum of voxels
        nrVoxels = np.sum(array)
        # Calculate volume
        volume = nrVoxels * pixelSpacing[0] * pixelSpacing[1] * pixelSpacing[2]
        # Return volume in mm3
        return volume


    def calcMetrics(self, pathFileClinical, pathFileAI, logDir, currStruct, flagAI):
        """
        Calculate metrics for each structure. 
        input: file paths for clinical and AI structire Nifti file and erro log directory
        output: data fro quantitative results
        More information: https://www.programmersought.com/article/32916932246/
        """
        conf = commonConfigClass() 
        # Construct logDir path
        logfilePath = os.path.join(logDir, 'logCalcMetricsError.txt')
        # Assign class to create results structure   
        class storeResults:
            pass
        # Initiate class and set default to NaN values 
        # Will be used when values can not be calculated 
        # as this variable is returned
        resultsQuant = storeResults()
        resultsQuant.avgSurfDist = np.nan
        resultsQuant.avgSurfDist_GTtoPred = np.nan
        resultsQuant.avgSurfDist_PredtoGT = np.nan
        resultsQuant.Hausdorff95 = np.nan
        resultsQuant.Dice = np.nan
        resultsQuant.surfDiceTol = np.nan
        resultsQuant.surfOverlapTol = np.nan
        resultsQuant.surfOverlapTol_GTtoPred = np.nan
        resultsQuant.surfOverlapTol_PredtoGT = np.nan
        # For volume
        resultsQuant.volumeGT = np.nan
        resultsQuant.volumePred = np.nan
        resultsQuant.volumeGT_cut = np.nan
        resultsQuant.volumePred_cut = np.nan

        # Assign surface_distance to another variable for readability
        methods = surface_distance  
        # Initialize classes
        readData = readDataMethodsClass()
        # Ground truth = Clinical data, Predriction = AI
        # Read and get pixel spacing
        # Do in try/excep block as some Nifti data might not exist even
        # if the structure exist in the list used to call on the files
        try: 
            [GT, pixelSpacingGT] = readData.readNiftiFile(pathFileClinical) 
            [Pred, pixelSpacingPred] = readData.readNiftiFile(pathFileAI)
            # If GT has empty data, return 
            if GT.sum() == 0: 
                print("GT Structure had empty data inside, skipping structure evaluation")
                print(pathFileClinical)
                # Print error to log file
                f = open(logfilePath, 'a')
                f.write("GT Structure had empty data inside, skipping structure evaluation" "\n")
                f.write(pathFileClinical + "\n")
                f.write("\n")
                f.close()
                # Return NaN values for resultsQuant
                return resultsQuant 

        except: 
            print("An exception occurred, Nifti data could not be found for GT or Pred, see below paths")
            print(pathFileClinical)
            print(pathFileAI)
            # Print error to log file
            f = open(logfilePath, 'a')
            f.write("One of following files could not be read \n")
            f.write(pathFileClinical + "\n")
            f.write(pathFileAI + "\n")
            f.write("\n")
            f.close()
            # Return NaN values for resultsQuant
            return resultsQuant 

        assert pixelSpacingGT == pixelSpacingPred, "Pixel spacing in GT and predicion does not match"
        # Define pixel spacing to use, does not matter as they are equal
        pixelSpacing = pixelSpacingGT
        assert len(pixelSpacingGT) == 3, "Pixel spacing must be 3D"
        # Calculate volume of GT and Pred
        volumeGT = self.calcNiftiVolume(GT, pixelSpacing)
        volumePred = self.calcNiftiVolume(Pred, pixelSpacing)
        # Convert data to boolean (forced as input type to surface_distance)
        GT = np.array(GT, dtype='bool')
        Pred = np.array(Pred, dtype='bool')
        # If guidelines between AI and clinic differ, cut cran/caud so that only the common structure is analyzed
        # Do not do for AI1_adapted and AI2_adapted as they are trained on part of the cohort data, no need for guideline adaption
        # NOT USED
        if '_adapted' not in flagAI:
            guide=pd.read_csv('Guidelines_diff.csv')
            # Modify to list
            guide_str = []
            for guide_str_tmp in guide['Structures']:
                guide_str.append(guide_str_tmp)
            if currStruct in guide_str:
                print('Adopting ' + currStruct + ' with respect to clinical guidelines in cran/caud direction')
                [GT,Pred]=self.guidelines_differ(GT,Pred)
                volumeGT_cut = self.calcNiftiVolume(GT, pixelSpacing)
                volumePred_cut = self.calcNiftiVolume(Pred, pixelSpacing)
            else:
                volumeGT_cut = np.NaN
                volumePred_cut = np.NaN
        else:
            volumeGT_cut = np.NaN
            volumePred_cut = np.NaN

        ###  Calculation of quantitative metrics ###
        try: 
            # Calculate surface distance difference (used later for all other calculations)
            sd_results = methods.compute_surface_distances(GT,Pred,[pixelSpacing[0],pixelSpacing[1],pixelSpacing[2]]) #Scale in mm per pixel direction
            # Average surface distance 
            resultsQuant.avgSurfDist = methods.compute_average_surface_distance(sd_results)
            resultsQuant.avgSurfDist_GTtoPred = resultsQuant.avgSurfDist[0] # See definition in function
            resultsQuant.avgSurfDist_PredtoGT = resultsQuant.avgSurfDist[1]
            # Hausdorff distance 
            resultsQuant.Hausdorff95 = methods.compute_robust_hausdorff(sd_results, 95) #Set percentage for hausdorff calculation
            # DICE 
            resultsQuant.Dice = methods.compute_dice_coefficient(GT,Pred)
            # Surface DICE at tolerance
            resultsQuant.surfDiceTol = methods.compute_surface_dice_at_tolerance(sd_results, 2)  #Tolerance as argument in mm
            # Surface overlap at tolerance
            resultsQuant.surfOverlapTol=methods.compute_surface_overlap_at_tolerance(sd_results, 2) #Tolerance as argument in mm
            resultsQuant.surfOverlapTol_GTtoPred = resultsQuant.surfOverlapTol[0]  # See definition in function
            resultsQuant.surfOverlapTol_PredtoGT = resultsQuant.surfOverlapTol[1]
            # Insert volume for uncut
            resultsQuant.volumeGT = volumeGT
            resultsQuant.volumePred = volumePred
            # If cut, insert volume
            resultsQuant.volumeGT_cut = volumeGT_cut
            resultsQuant.volumePred_cut = volumePred_cut

        except: 
            print("An exception occurred in calculation of metrics")
            # Print error to log file
            f = open(logfilePath, 'a')
            f.write("An exception occurred in calculation of metrics" + "\n")
            f.write(pathFileClinical + "\n")
            f.write(pathFileAI + "\n")
            f.write("\n")
            f.close()
        # Return data
        return resultsQuant
