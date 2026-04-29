# Load internal Python modules
from commonConfig import commonConfigClass
from evalMethods import evalMethodsClass
from dataLoadMethods import dataLoadMethodsClass
from readDataMethods import readDataMethodsClass
from analysisMethods import analysisMethodsClass
from PlotData import plotDataClass

# Load external Python packages
import numpy as np
import os
import glob

# TODO: Nothing

# Init needed class instances
conf = commonConfigClass()          # Configuration
evaluation = evalMethodsClass()     # Evaluate data
data = dataLoadMethodsClass()       # Load and create data from DICOM
readData = readDataMethodsClass()   # Read data from Nifti files
analysis = analysisMethodsClass()   # Plots and statistics for metrics
plotData = plotDataClass()          # Summary plots and statistics

### OPTIONS ###
# Set what anatomy to work on
evalAnatomy = 'HeadAndNeck' #Values: 'Prostate', 'Brain' or 'HeadAndNeck'
#evalAnatomy = 'Prostate' #Values: 'Prostate', 'Brain' or 'HeadAndNeck'
#evalAnatomy = 'Brain' #Values: 'Prostate', 'Brain' or 'HeadAndNeck'
# Set study cohort name
evalStudyCohort = 'ARTSCAN3' #Prostate values: 'MR-OPERA','MR-PROTECT' #Brain values: 'MRIOnly-validation','MRIOnly-treatment' #HeadAndNeck values: ARTSCAN3
#evalStudyCohort = 'MR-OPERA' #Prostate values: 'MR-OPERA','MR-PROTECT' #Brain values: 'MRIOnly-validation','MRIOnly-treatment' #HeadAndNeck values: ARTSCAN3 
#evalStudyCohort = 'MRIOnly-validation' #Prostate values: 'MR-OPERA','MR-PROTECT' #Brain values: 'MRIOnly-validation','MRIOnly-treatment' #HeadAndNeck values: ARTSCAN3 
# Set options True or False for what to export
optListDataExport = False #List with RT structures
optStructDataExport = False #Nifti files
# Set option to result export
optResultExport = False
# Set option to run analysis
optAnalysisExport = True
# Set option to create boxplot for the adapted data
optBoxplotAdapted = False
# Set option to plot data and print summary .csv. 
optPlotData = True
# Set option to output extreme values, SET THRESHOLD ON ROW 291-295
optExtreme = False
### END OPTIONS ###

# Get current directory
codePath = os.path.dirname(os.path.realpath(__file__))
# CD to that directory, files are called later without full reference
os.chdir(codePath)

# Get data directories and configuration depending on chosen anatomy 
# The call of 'conf' is dependent on the config class being initiated the variable name 'conf' 
# General input configuration
DataDir = eval('conf.' + str(evalAnatomy) + '.dataDir')
DataDir = os.path.join(DataDir, evalStudyCohort) #Add study cohort to path
CTName = eval('conf.' + str(evalAnatomy) + '.CTName')
RTStructBase = eval('conf.' + str(evalAnatomy) + '.RTStructBase')
# Clinical RT structures 
RTStructClinical = eval('conf.' + str(evalAnatomy) + '.RTStructClinical')
RTStructListClinical = eval('conf.' + str(evalAnatomy) + '.RTStructListClinical')
DirOutClinical = data.createDir(os.path.join(conf.base.dataOutputDir, evalAnatomy, evalStudyCohort, 'Clinical'))
QuantResultsClinical = eval('conf.' + str(evalAnatomy) + '.QuantResults')
# AI1 structures 
RTStructAI1 = eval('conf.' + str(evalAnatomy) + '.RTStructAI1')
RTStructListAI1 = eval('conf.' + str(evalAnatomy) + '.RTStructListAI1')
RTStructResultsAI1 = eval('conf.' + str(evalAnatomy) + '.RTStructResultsAI1')
DirOutAI1 = data.createDir(os.path.join(conf.base.dataOutputDir, evalAnatomy, evalStudyCohort, 'AI1'))
AnalStructsAI1 = eval('conf.' + str(evalAnatomy) + '.AnalyseStructuresAI1')
AnalStructsAI1Path = os.path.join(codePath, AnalStructsAI1)
# AI2 structures 
RTStructAI2 = eval('conf.' + str(evalAnatomy) + '.RTStructAI2')
RTStructListAI2 = eval('conf.' + str(evalAnatomy) + '.RTStructListAI2')
RTStructResultsAI2 = eval('conf.' + str(evalAnatomy) + '.RTStructResultsAI2')
DirOutAI2 = data.createDir(os.path.join(conf.base.dataOutputDir, evalAnatomy, evalStudyCohort, 'AI2'))
AnalStructsAI2 = eval('conf.' + str(evalAnatomy) + '.AnalyseStructuresAI2')
AnalStructsAI2Path = os.path.join(codePath, AnalStructsAI2)

if evalAnatomy == 'Prostate' and evalStudyCohort == 'MR-OPERA':
    # AI1 adapted structures 
    RTStructAI1_adapted = eval('conf.' + str(evalAnatomy) + '.RTStructAI1_adapted')
    RTStructListAI1_adapted = eval('conf.' + str(evalAnatomy) + '.RTStructListAI1_adapted')
    RTStructResultsAI1_adapted = eval('conf.' + str(evalAnatomy) + '.RTStructResultsAI1_adapted')
    DirOutAI1_adapted = data.createDir(os.path.join(conf.base.dataOutputDir, evalAnatomy, evalStudyCohort, 'AI1_adapted'))
    AnalStructsAI1_adapted = eval('conf.' + str(evalAnatomy) + '.AnalyseStructuresAI1_adapted')
    AnalStructsAI1Path_adapted = os.path.join(codePath, AnalStructsAI1_adapted)
    # AI2 adapted structures 
    RTStructAI2_adapted = eval('conf.' + str(evalAnatomy) + '.RTStructAI2_adapted')
    RTStructListAI2_adapted = eval('conf.' + str(evalAnatomy) + '.RTStructListAI2_adapted')
    RTStructResultsAI2_adapted = eval('conf.' + str(evalAnatomy) + '.RTStructResultsAI2_adapted')
    DirOutAI2_adapted = data.createDir(os.path.join(conf.base.dataOutputDir, evalAnatomy, evalStudyCohort, 'AI2_adapted'))
    AnalStructsAI2_adapted = eval('conf.' + str(evalAnatomy) + '.AnalyseStructuresAI2_adapted')
    AnalStructsAI2Path_adapted = os.path.join(codePath, AnalStructsAI2_adapted)


### Create Nifti files ###
# Export structure CSV list and structure data for all patients for given anatomy, Clinical, AI2 and AI2. 
# Options controls the output. 
# Clinical
data.exportRTStructAllPat(DataDir, DirOutClinical, CTName, RTStructBase, RTStructClinical, RTStructListClinical, optListDataExport, optStructDataExport) 
data.getStructureCount(DirOutClinical,RTStructListClinical)
# AI 1
data.exportRTStructAllPat(DataDir, DirOutAI1, CTName, RTStructBase, RTStructAI1, RTStructListAI1, optListDataExport, optStructDataExport)
data.getStructureCount(DirOutAI1,RTStructListAI1)
# AI 2
data.exportRTStructAllPat(DataDir, DirOutAI2, CTName, RTStructBase, RTStructAI2, RTStructListAI2, optListDataExport, optStructDataExport)
data.getStructureCount(DirOutAI2,RTStructListAI2)
if evalAnatomy == 'Prostate' and evalStudyCohort == 'MR-OPERA':
    # AI 1 adapted
    data.exportRTStructAllPat(DataDir, DirOutAI1_adapted, CTName, RTStructBase, RTStructAI1_adapted, RTStructListAI1_adapted, optListDataExport, optStructDataExport)
    data.getStructureCount(DirOutAI1_adapted,RTStructListAI1_adapted)
    # AI 2 adapted
    data.exportRTStructAllPat(DataDir, DirOutAI2_adapted, CTName, RTStructBase, RTStructAI2_adapted, RTStructListAI2_adapted, optListDataExport, optStructDataExport)
    data.getStructureCount(DirOutAI2_adapted,RTStructListAI2_adapted)
    pass

### Export results ###
if optResultExport: 
    # Evaluate clinical structures vs one selcted AI method (example for 'AI1', observe input DirOutAI1, RTStructResultsAI1, 'AI1')
    evaluation.evaluateAllPatAllStructures(DataDir, RTStructBase, RTStructClinical, QuantResultsClinical, DirOutClinical, DirOutAI1, RTStructResultsAI1, codePath, 'AI1')
    evaluation.evaluateAllPatAllStructures(DataDir, RTStructBase, RTStructClinical, QuantResultsClinical, DirOutClinical, DirOutAI2, RTStructResultsAI2, codePath, 'AI2')
    if evalAnatomy == 'Prostate' and evalStudyCohort == 'MR-OPERA':
        evaluation.evaluateAllPatAllStructures(DataDir, RTStructBase, RTStructClinical, QuantResultsClinical, DirOutClinical, DirOutAI1_adapted, RTStructResultsAI1_adapted, codePath, 'AI1_adapted')
        evaluation.evaluateAllPatAllStructures(DataDir, RTStructBase, RTStructClinical, QuantResultsClinical, DirOutClinical, DirOutAI2_adapted, RTStructResultsAI2_adapted, codePath, 'AI2_adapted')
        pass

### Analys exported results ###
if optAnalysisExport:
    # Reading results from csv-files to DataFrames and plotting the data
    DiceAI1, HausdorffAI1, AvgSurfaceDistAI1, AvgSurfaceDist_GTtoPredAI1, AvgSurfaceDist_PredtoGTAI1, SurfaceDiceToleranceAI1, SurfaceOverlapToleranceAI1, SurfaceOverlapTolerance_GTtoPredAI1, SurfaceOverlapTolerance_PredtoGTAI1, volumeGTAI1, volumePredAI1, volumeGT_cutAI1, volumePred_cutAI1 = analysis.csv_to_DataFrame(DirOutClinical, QuantResultsClinical, AnalStructsAI1Path, 'AI1')
    DiceAI2, HausdorffAI2, AvgSurfaceDistAI2, AvgSurfaceDist_GTtoPredAI2, AvgSurfaceDist_PredtoGTAI2, SurfaceDiceToleranceAI2, SurfaceOverlapToleranceAI2, SurfaceOverlapTolerance_GTtoPredAI2, SurfaceOverlapTolerance_PredtoGTAI2, volumeGTAI2, volumePredAI2, volumeGT_cutAI2, volumePred_cutAI2 = analysis.csv_to_DataFrame(DirOutClinical, QuantResultsClinical, AnalStructsAI2Path, 'AI2')
    if evalAnatomy == 'Prostate' and evalStudyCohort == 'MR-OPERA':
        DiceAI1_adapted, HausdorffAI1_adapted, AvgSurfaceDistAI1_adapted, AvgSurfaceDist_GTtoPredAI1_adapted, AvgSurfaceDist_PredtoGTAI1_adapted, SurfaceDiceToleranceAI1_adapted, SurfaceOverlapToleranceAI1_adapted, SurfaceOverlapTolerance_GTtoPredAI1_adapted, SurfaceOverlapTolerance_PredtoGTAI1_adapted, volumeGTAI1_adapted, volumePredAI1_adapted, volumeGT_cutAI1_adapted, volumePred_cutAI1_adapted = analysis.csv_to_DataFrame(DirOutClinical, QuantResultsClinical, AnalStructsAI1Path_adapted, 'AI1_adapted')
        DiceAI2_adapted, HausdorffAI2_adapted, AvgSurfaceDistAI2_adapted, AvgSurfaceDist_GTtoPredAI2_adapted, AvgSurfaceDist_PredtoGTAI2_adapted, SurfaceDiceToleranceAI2_adapted, SurfaceOverlapToleranceAI2_adapted, SurfaceOverlapTolerance_GTtoPredAI2_adapted, SurfaceOverlapTolerance_PredtoGTAI2_adapted, volumeGTAI2_adapted, volumePredAI2_adapted, volumeGT_cutAI2_adapted, volumePred_cutAI2_adapted = analysis.csv_to_DataFrame(DirOutClinical, QuantResultsClinical, AnalStructsAI2Path_adapted, 'AI2_adapted')
        pass
    # Printing the volumes in separate csv-files
    # flagAI = AI1
    analysis.getVolumes(volumeGTAI1,'volumeGT (mm3)','AI1',evalAnatomy,DirOutClinical,QuantResultsClinical)
    analysis.getVolumes(volumePredAI1,'volumePred (mm3)','AI1',evalAnatomy,DirOutClinical,QuantResultsClinical)
    analysis.getVolumes(volumeGT_cutAI1,'volumeGT_cut (mm3)','AI1',evalAnatomy,DirOutClinical,QuantResultsClinical)
    analysis.getVolumes(volumePred_cutAI1,'volumePred_cut (mm3)','AI1',evalAnatomy,DirOutClinical,QuantResultsClinical)
    # flagAI = AI2
    analysis.getVolumes(volumeGTAI2,'volumeGT (mm3)','AI2',evalAnatomy,DirOutClinical,QuantResultsClinical)
    analysis.getVolumes(volumePredAI2,'volumePred (mm3)','AI2',evalAnatomy,DirOutClinical,QuantResultsClinical)
    analysis.getVolumes(volumeGT_cutAI2,'volumeGT_cut (mm3)','AI2',evalAnatomy,DirOutClinical,QuantResultsClinical)
    analysis.getVolumes(volumePred_cutAI2,'volumePred_cut (mm3)','AI2',evalAnatomy,DirOutClinical,QuantResultsClinical)
    if evalAnatomy == 'Prostate' and evalStudyCohort == 'MR-OPERA':
        # flagAI=AI1_adapted
        analysis.getVolumes(volumeGTAI1_adapted,'volumeGT (mm3)','AI1_adapted',evalAnatomy,DirOutClinical,QuantResultsClinical)
        analysis.getVolumes(volumePredAI1_adapted,'volumePred (mm3)','AI1_adapted',evalAnatomy,DirOutClinical,QuantResultsClinical)
        analysis.getVolumes(volumeGT_cutAI1_adapted,'volumeGT_cut (mm3)','AI1_adapted',evalAnatomy,DirOutClinical,QuantResultsClinical)
        analysis.getVolumes(volumePred_cutAI1_adapted,'volumePred_cut (mm3)','AI1_adapted',evalAnatomy,DirOutClinical,QuantResultsClinical)
        # flagAI=AI2_adapted
        analysis.getVolumes(volumeGTAI2_adapted,'volumeGT (mm3)','AI2_adapted',evalAnatomy,DirOutClinical,QuantResultsClinical)
        analysis.getVolumes(volumePredAI2_adapted,'volumePred (mm3)','AI2_adapted',evalAnatomy,DirOutClinical,QuantResultsClinical)
        analysis.getVolumes(volumeGT_cutAI2_adapted,'volumeGT_cut (mm3)','AI2_adapted',evalAnatomy,DirOutClinical,QuantResultsClinical)
        analysis.getVolumes(volumePred_cutAI2_adapted,'volumePred_cut (mm3)','AI2_adapted',evalAnatomy,DirOutClinical,QuantResultsClinical)

    # *** Creating box plots for each metric***
    # flagAI=AI1
    analysis.boxplotData(DiceAI1, 'Dice', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(HausdorffAI1, 'Hausdorff 95 (mm)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(AvgSurfaceDist_GTtoPredAI1, 'AvgSurfaceDist_GTtoPred (mm)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(AvgSurfaceDist_PredtoGTAI1, 'AvgSurfaceDist_PredtoGT (mm)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(SurfaceDiceToleranceAI1, 'SurfaceDiceTolerance', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(SurfaceOverlapTolerance_GTtoPredAI1, 'SurfaceOverlapTolerance_GTtoPred', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(SurfaceOverlapTolerance_PredtoGTAI1, 'SurfaceOverlapTolerance_PredtoGT', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(volumeGTAI1, 'volumeGT (mm3)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(volumePredAI1, 'volumePred (mm3)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(volumeGT_cutAI1, 'volumeGT_cut (mm3)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(volumePred_cutAI1, 'volumePred_cut (mm3)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    # flagAI=AI2
    analysis.boxplotData(DiceAI2, 'Dice','AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(HausdorffAI2, 'Hausdorff 95 (mm)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(AvgSurfaceDist_GTtoPredAI2, 'AvgSurfaceDist_GTtoPred (mm)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(AvgSurfaceDist_PredtoGTAI2, 'AvgSurfaceDist_PredtoGT (mm)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(SurfaceDiceToleranceAI2, 'SurfaceDiceTolerance', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(SurfaceOverlapTolerance_GTtoPredAI2, 'SurfaceOverlapTolerance_GTtoPred', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(SurfaceOverlapTolerance_PredtoGTAI2, 'SurfaceOverlapTolerance_PredtoGT', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(volumeGTAI2, 'volumeGT (mm3)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(volumePredAI2, 'volumePred (mm3)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(volumeGT_cutAI2, 'volumeGT_cut (mm3)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.boxplotData(volumePred_cutAI2, 'volumePred_cut (mm3)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    if evalAnatomy == 'Prostate' and evalStudyCohort == 'MR-OPERA':
        if optBoxplotAdapted:
            # flagAI=AI1_adapted
            analysis.boxplotData(DiceAI1_adapted, 'Dice', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(HausdorffAI1_adapted, 'Hausdorff 95 (mm)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(AvgSurfaceDist_GTtoPredAI1_adapted, 'AvgSurfaceDist_GTtoPred (mm)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(AvgSurfaceDist_PredtoGTAI1_adapted, 'AvgSurfaceDist_PredtoGT (mm)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(SurfaceDiceToleranceAI1_adapted, 'SurfaceDiceTolerance', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(SurfaceOverlapTolerance_GTtoPredAI1_adapted, 'SurfaceOverlapTolerance_GTtoPred', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(SurfaceOverlapTolerance_PredtoGTAI1_adapted, 'SurfaceOverlapTolerance_PredtoGT', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(volumeGTAI1_adapted, 'volumeGT (mm3)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(volumePredAI1_adapted, 'volumePred (mm3)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(volumeGT_cutAI1_adapted, 'volumeGT_cut (mm3)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(volumePred_cutAI1_adapted, 'volumePred_cut (mm3)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            # flagAI=AI2_adapted
            analysis.boxplotData(DiceAI2_adapted, 'Dice', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(HausdorffAI2_adapted, 'Hausdorff 95 (mm)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(AvgSurfaceDist_GTtoPredAI2_adapted, 'AvgSurfaceDist_GTtoPred (mm)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(AvgSurfaceDist_PredtoGTAI2_adapted, 'AvgSurfaceDist_PredtoGT (mm)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(SurfaceDiceToleranceAI2_adapted, 'SurfaceDiceTolerance', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(SurfaceOverlapTolerance_GTtoPredAI2_adapted, 'SurfaceOverlapTolerance_GTtoPred', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(SurfaceOverlapTolerance_PredtoGTAI2_adapted, 'SurfaceOverlapTolerance_PredtoGT', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(volumeGTAI2_adapted, 'volumeGT (mm3)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(volumePredAI2_adapted, 'volumePred (mm3)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(volumeGT_cutAI2_adapted, 'volumeGT_cut (mm3)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
            analysis.boxplotData(volumePred_cutAI2_adapted, 'volumePred_cut (mm3)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
 
    # *** Descriptive statistics for each metric ***
    # flagAI=AI1
    analysis.descriptiveStatistics(DiceAI1, 'Dice', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(HausdorffAI1, 'Hausdorff 95 (mm)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(AvgSurfaceDist_GTtoPredAI1, 'AvgSurfaceDist_GTtoPred (mm)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(AvgSurfaceDist_PredtoGTAI1, 'AvgSurfaceDist_PredtoGT (mm)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(SurfaceDiceToleranceAI1, 'SurfaceDiceTolerance', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(SurfaceOverlapTolerance_GTtoPredAI1, 'SurfaceOverlapTolerance_GTtoPred', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(SurfaceOverlapTolerance_PredtoGTAI1, 'SurfaceOverlapTolerance_PredtoGT', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(volumeGTAI1, 'volumeGT (mm3)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(volumePredAI1, 'volumePred (mm3)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(volumeGT_cutAI1, 'volumeGT_cut (mm3)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(volumePred_cutAI1, 'volumePred_cut (mm3)', 'AI1', evalAnatomy, DirOutClinical, QuantResultsClinical)
    # flagAI=AI2
    analysis.descriptiveStatistics(DiceAI2, 'Dice', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(HausdorffAI2, 'Hausdorff 95 (mm)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(AvgSurfaceDist_GTtoPredAI2, 'AvgSurfaceDist_GTtoPred (mm)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(AvgSurfaceDist_PredtoGTAI2, 'AvgSurfaceDist_PredtoGT (mm)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(SurfaceDiceToleranceAI2, 'SurfaceDiceTolerance', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(SurfaceOverlapTolerance_GTtoPredAI2, 'SurfaceOverlapTolerance_GTtoPred', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(SurfaceOverlapTolerance_PredtoGTAI2, 'SurfaceOverlapTolerance_PredtoGT', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(volumeGTAI2, 'volumeGT (mm3)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(volumePredAI2, 'volumePred (mm3)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(volumeGT_cutAI2, 'volumeGT_cut (mm3)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    analysis.descriptiveStatistics(volumePred_cutAI2, 'volumePred_cut (mm3)', 'AI2', evalAnatomy, DirOutClinical, QuantResultsClinical)
    if evalAnatomy == 'Prostate' and evalStudyCohort == 'MR-OPERA':
        # flagAI=AI1_adapted
        analysis.descriptiveStatistics(DiceAI1_adapted, 'Dice', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(HausdorffAI1_adapted, 'Hausdorff 95 (mm)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(AvgSurfaceDist_GTtoPredAI1_adapted, 'AvgSurfaceDist_GTtoPred (mm)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(AvgSurfaceDist_PredtoGTAI1_adapted, 'AvgSurfaceDist_PredtoGT (mm)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(SurfaceDiceToleranceAI1_adapted, 'SurfaceDiceTolerance', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(SurfaceOverlapTolerance_GTtoPredAI1_adapted, 'SurfaceOverlapTolerance_GTtoPred', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(SurfaceOverlapTolerance_PredtoGTAI1_adapted, 'SurfaceOverlapTolerance_PredtoGT', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(volumeGTAI1_adapted, 'volumeGT (mm3)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(volumePredAI1_adapted, 'volumePred (mm3)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(volumeGT_cutAI1_adapted, 'volumeGT_cut (mm3)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(volumePred_cutAI1_adapted, 'volumePred_cut (mm3)', 'AI1_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        # flagAI=AI2_adapted
        analysis.descriptiveStatistics(DiceAI2_adapted, 'Dice', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(HausdorffAI2_adapted, 'Hausdorff 95 (mm)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(AvgSurfaceDist_GTtoPredAI2_adapted, 'AvgSurfaceDist_GTtoPred (mm)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(AvgSurfaceDist_PredtoGTAI2_adapted, 'AvgSurfaceDist_PredtoGT (mm)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(SurfaceDiceToleranceAI2_adapted, 'SurfaceDiceTolerance', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(SurfaceOverlapTolerance_GTtoPredAI2_adapted, 'SurfaceOverlapTolerance_GTtoPred', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(SurfaceOverlapTolerance_PredtoGTAI2_adapted, 'SurfaceOverlapTolerance_PredtoGT', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(volumeGTAI2_adapted, 'volumeGT (mm3)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(volumePredAI2_adapted, 'volumePred (mm3)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(volumeGT_cutAI2_adapted, 'volumeGT_cut (mm3)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)
        analysis.descriptiveStatistics(volumePred_cutAI2_adapted, 'volumePred_cut (mm3)', 'AI2_adapted', evalAnatomy, DirOutClinical, QuantResultsClinical)

### Plot Data - Summary ###
if optPlotData:
    adapted = False
    plotData.Plotmain('DSC_sDSC_HD',DirOutClinical,evalAnatomy,adapted)                  # Plot DICE, surface DICE and Hausdorff distance
    plotData.Plotmain('MSD_sOverlap',DirOutClinical,evalAnatomy,adapted)                 # Plot MSD and surface overlapif evalAnatomy == 'Prostate' and evalStudyCohort == 'MR-OPERA':
    if evalAnatomy == 'Prostate' and evalStudyCohort == 'MR-OPERA':
        adapted = True
        plotData.Plotmain('DSC_sDSC_HD',DirOutClinical,evalAnatomy,adapted)                  # Plot DICE, surface DICE and Hausdorff distance
        plotData.Plotmain('MSD_sOverlap',DirOutClinical,evalAnatomy,adapted)                 # Plot MSD and surface overlap

### Find high/low values of all metrics ###
if optExtreme:
    if evalAnatomy == 'Prostate':
        prefixPatient = 'SeS'
    elif evalAnatomy == 'Brain':
        prefixPatient = 'Pat'
    elif evalAnatomy == 'HeadAndNeck':
        prefixPatient = 'ART'
    plotData.findMetricValue(prefixPatient,DirOutClinical,'Dice',0.1,0.98)                     # Low: 10%, High: 98%
    plotData.findMetricValue(prefixPatient,DirOutClinical,'Hausdorff 95% Robust',0.7,50)       # Low: 0.7 mm, High: 50 mm
    plotData.findMetricValue(prefixPatient,DirOutClinical,'AvgSurfaceDist',0.13,20)            # Low: 0.13 mm, High: 20 mm
    plotData.findMetricValue(prefixPatient,DirOutClinical,'SurfaceDiceTolerance',0.1,0.99999)   # Low: 10%, High: 99.999%
    plotData.findMetricValue(prefixPatient,DirOutClinical,'SurfaceOverlapTolerance',0.1,0.99999)  # Low: 10%, High: 98%
    
