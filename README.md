# RTStructEval
Evaluation framework of automatic analysis of DICOM radiotherapy structures (e.g. deep learning segmentation model-generated) compared to ground truth data.

In MainEval.py the data sets are defined together with the data and output paths. 
Specifically, the following parameters should be set:
evalAnatomy - Anatomy region
evalStudyCohort - Name of dataset

Each data set should be evaluated one by one. 
The framework works by first extracting each RT structure from the data into Nifti files. 
This extraction is done for both datasets.
Nifti files are then loaded into numpy arrays and quantitatively evaluated using the software package Surface Distance https://github.com/deepmind/surface-distance.
The output geometrical metrics are saved in patient specific CSV files. 
The data can be plotted, and the settings of the plots can be changed in PlotData.py.
All steps can be controlled by the section in the MainEval.py, meaning that isolated steps can be run by changing status of the following tasks:  
optListDataExport, optStructDataExport, optResultExport, optAnalysisExport, optBoxplotAdapted, optPlotData, optExtreme

The organs at risk segmentations to be analyzed should be listed in csv files, like e.g. BrainAnalyseStructs_A1.csv.
If the names of the segmentations are not identical between the analyzed and ground truth data, this could be configured in KeyNames.csv. 
If the ground truth data is biased in the superior/inferior extent due to the location of the target, by listing these organs in Guidelines_diff.csv only overlapping slices would be taken into consideration.
If a fine-tuned version of a model is available, there is a possibility to analyze both the initial and the finetuned (adapted) model. This can be set in mainEval.py on row 80 and on all following tasks. 

Package Surface distance version 2.0 needs to be downloaded prior to usage of this framework.

Imaging and delineation data needs to be i DICOM-format and store in one folder per model evaluation. Folder structure for CT: DATASET -- Patient -- CT -- DCM CT-file. Folder structure for STRUCT: DATASET -- Patient -- STRUCT -- MODEL/GROUND TRUTH -- DCM STRUCT-file. 

Contact: jenny.gorgisyan@skane.se