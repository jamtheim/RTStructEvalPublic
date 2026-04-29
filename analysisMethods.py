import pandas as pd
import os
import matplotlib.pyplot as plt 
import numpy as np
import seaborn as sns


class analysisMethodsClass:
    
    """
    Class reading csv-files with results and plotting boxplots 
    """

    def __init__ (self):
            """
            Init function
            """
            pass


    def csv_to_DataFrame(self, dataDirNiftiClinical, QuantResultsDirPath, empty_path, flagAI): 
        """
        Reading results from csv-files and converting to DataFrames
        dataDirNiftiClinical=pathway to nifti files, QuantResultsDirPath=pathway to results, empty_path=pathway for csv-file containing evaluated structure names, flagAI= AI1/AI2
        """
        # Set data_path file path
        data_pathway = os.path.join(dataDirNiftiClinical, QuantResultsDirPath)
        # creating an empty DataFrame only containting names of structures and metrics
        Metrics=pd.read_csv(empty_path)
        # evaluated structures                                 
        Structures_evaluated=Metrics["Structure"]                          
        # creating empty DataFrames for each metric
        Dice=Metrics[["Structure", "Dice"]]   
        print(Dice)                             
        Hausdorff=Metrics[["Structure", "Hausdorff 95% (Robust)"]]
        AvgSurfaceDist=Metrics[["Structure", "AvgSurfaceDist"]]
        AvgSurfaceDist_GTtoPred=Metrics[["Structure", "AvgSurfaceDist_GTtoPred"]]
        AvgSurfaceDist_PredtoGT=Metrics[["Structure", "AvgSurfaceDist_PredtoGT"]]
        SurfaceDiceTolerance=Metrics[["Structure", "SurfaceDiceTolerance"]]
        SurfaceOverlapTolerance=Metrics[["Structure", "SurfaceOverlapTolerance"]]
        SurfaceOverlapTolerance_GTtoPred=Metrics[["Structure", "SurfaceOverlapTolerance_GTtoPred"]]
        SurfaceOverlapTolerance_PredtoGT=Metrics[["Structure", "SurfaceOverlapTolerance_PredtoGT"]]
        volumeGT=Metrics[["Structure", "volumeGT"]]
        volumePred=Metrics[["Structure", "volumePred"]]
        volumeGT_cut=Metrics[["Structure", "volumeGT_cut"]]
        volumePred_cut=Metrics[["Structure", "volumePred_cut"]]


        # Loop over csv-files for each patient
        for patient_csv in os.listdir(data_pathway): 
            # selecting csv-files ending with flagAI (AI1 or AI2, AI1_adapted or AI2_adapted)                       
            if patient_csv.endswith(flagAI + ".csv"):    
                print(patient_csv)   
                patient_id = patient_csv.replace(".csv", "")                     
                pathway_csv=os.path.join(data_pathway, patient_csv)         
                patient_data=pd.read_csv(pathway_csv)  
                # Saving data for evaluated strucutes   
                data_eval_struct=patient_data[patient_data["Structure"].isin(Structures_evaluated)] 
                # Picking out data for each metric
                Dice_pat=data_eval_struct[["Structure", "Dice"]]          
                Hausdorff_pat=data_eval_struct[["Structure", "Hausdorff 95% (Robust)"]]
                AvgSurfaceDist_pat=data_eval_struct[["Structure", "AvgSurfaceDist"]]
                AvgSurfaceDist_GTtoPred_pat=data_eval_struct[["Structure", "AvgSurfaceDist_GTtoPred"]]
                AvgSurfaceDist_PredtoGT_pat=data_eval_struct[["Structure", "AvgSurfaceDist_PredtoGT"]]
                SurfaceDiceTolerance_pat=data_eval_struct[["Structure", "SurfaceDiceTolerance"]]
                SurfaceOverlapTolerance_pat=data_eval_struct[["Structure", "SurfaceOverlapTolerance"]]
                SurfaceOverlapTolerance_GTtoPred_pat=data_eval_struct[["Structure", "SurfaceOverlapTolerance_GTtoPred"]]
                SurfaceOverlapTolerance_PredtoGT_pat=data_eval_struct[["Structure", "SurfaceOverlapTolerance_PredtoGT"]]
                volumeGT_pat=data_eval_struct[["Structure", "volumeGT"]]
                volumePred_pat=data_eval_struct[["Structure", "volumePred"]]
                volumeGT_cut_pat=data_eval_struct[["Structure", "volumeGT_cut"]]
                volumePred_cut_pat=data_eval_struct[["Structure", "volumePred_cut"]]

                # Merge in the data for each patient, for each metric
                Dice_pat = Dice_pat.rename(columns={"Dice": f"Dice_{patient_id}"})
                Dice=pd.merge(Dice, Dice_pat, how="left", on="Structure")
                Hausdorff_pat = Hausdorff_pat.rename(columns={"Hausdorff 95% (Robust)": f"Hausdorff 95% (Robust)_{patient_id}"})
                Hausdorff=pd.merge(Hausdorff, Hausdorff_pat, how="left", on="Structure")
                AvgSurfaceDist_pat = AvgSurfaceDist_pat.rename(columns={"AvgSurfaceDist": f"AvgSurfaceDist_{patient_id}"})
                AvgSurfaceDist=pd.merge(AvgSurfaceDist, AvgSurfaceDist_pat, how="left", on="Structure")
                AvgSurfaceDist_GTtoPred_pat = AvgSurfaceDist_GTtoPred_pat.rename(columns={"AvgSurfaceDist_GTtoPred": f"AvgSurfaceDist_GTtoPred_{patient_id}"})
                AvgSurfaceDist_GTtoPred=pd.merge(AvgSurfaceDist_GTtoPred, AvgSurfaceDist_GTtoPred_pat, how="left", on="Structure")
                AvgSurfaceDist_PredtoGT_pat = AvgSurfaceDist_PredtoGT_pat.rename(columns={"AvgSurfaceDist_PredtoGT": f"AvgSurfaceDist_PredtoGT_{patient_id}"})
                AvgSurfaceDist_PredtoGT=pd.merge(AvgSurfaceDist_PredtoGT, AvgSurfaceDist_PredtoGT_pat, how="left", on="Structure")
                SurfaceDiceTolerance_pat = SurfaceDiceTolerance_pat.rename(columns={"SurfaceDiceTolerance": f"SurfaceDiceTolerance_{patient_id}"})
                SurfaceDiceTolerance=pd.merge(SurfaceDiceTolerance, SurfaceDiceTolerance_pat, how="left", on="Structure")
                SurfaceOverlapTolerance_pat = SurfaceOverlapTolerance_pat.rename(columns={"SurfaceOverlapTolerance": f"SurfaceOverlapTolerance_{patient_id}"})
                SurfaceOverlapTolerance=pd.merge(SurfaceOverlapTolerance, SurfaceOverlapTolerance_pat, how="left", on="Structure")
                SurfaceOverlapTolerance_GTtoPred_pat = SurfaceOverlapTolerance_GTtoPred_pat.rename(columns={"SurfaceOverlapTolerance_GTtoPred": f"SurfaceOverlapTolerance_GTtoPred_{patient_id}"})
                SurfaceOverlapTolerance_GTtoPred=pd.merge(SurfaceOverlapTolerance_GTtoPred, SurfaceOverlapTolerance_GTtoPred_pat, how="left", on="Structure")
                SurfaceOverlapTolerance_PredtoGT_pat = SurfaceOverlapTolerance_PredtoGT_pat.rename(columns={"SurfaceOverlapTolerance_PredtoGT": f"SurfaceOverlapTolerance_PredtoGT_{patient_id}"})
                SurfaceOverlapTolerance_PredtoGT=pd.merge(SurfaceOverlapTolerance_PredtoGT, SurfaceOverlapTolerance_PredtoGT_pat, how="left", on="Structure")
                volumeGT_pat = volumeGT_pat.rename(columns={"volumeGT": f"volumeGT_{patient_id}"})
                volumeGT=pd.merge(volumeGT, volumeGT_pat, how="left", on="Structure")
                volumePred_pat = volumePred_pat.rename(columns={"volumePred": f"volumePred_{patient_id}"})
                volumePred=pd.merge(volumePred, volumePred_pat, how="left", on="Structure")
                volumeGT_cut_pat = volumeGT_cut_pat.rename(columns={"volumeGT_cut": f"volumeGT_cut_{patient_id}"})
                volumeGT_cut=pd.merge(volumeGT_cut, volumeGT_cut_pat, how="left", on="Structure")
                volumePred_cut_pat = volumePred_cut_pat.rename(columns={"volumePred_cut": f"volumePred_cut_{patient_id}"})
                volumePred_cut=pd.merge(volumePred_cut, volumePred_cut_pat, how="left", on="Structure")
                
        # Return data
        return Dice, Hausdorff, AvgSurfaceDist, AvgSurfaceDist_GTtoPred, AvgSurfaceDist_PredtoGT, SurfaceDiceTolerance, SurfaceOverlapTolerance, SurfaceOverlapTolerance_GTtoPred, SurfaceOverlapTolerance_PredtoGT, volumeGT, volumePred, volumeGT_cut, volumePred_cut
        

    def checkNumberPatients(self, data, evalAnatomy):
        """
        Check that the number of patients in the plots are equal to the number of evaluated patients 
        """
        if evalAnatomy == 'Prostate':
            number_of_patients = 55       # 54 patients + first row
        if evalAnatomy == 'Brain':
            number_of_patients = 39       # 38 patients + first row
        if evalAnatomy == 'HeadAndNeck':
            number_of_patients = 37       # 36 patients + first row
        assert data.shape[0]==number_of_patients,"Number of patients in dataInput are not equal to all of the patients"
        

    def annotate_boxplot(self, inputText, bpdict, annotate_params=None,
                     x_offset=0.00, x_loc=0,
                     text_offset_x=-19,
                     text_offset_y=5):
        """Annotates a matplotlib boxplot with labels marking various centile levels.
        Code collected and modified from http://blog.rtwilson.com/automatically-annotating-a-boxplot-in-matplotlib/

        Parameters:
        - bpdict: The dict returned from the matplotlib `boxplot` function. If you're using pandas you can
        get this dict by setting `return_type='dict'` when calling `df.boxplot()`.
        - annotate_params: Extra parameters for the plt.annotate function. The default setting uses standard arrows
        and offsets the text based on other parameters passed to the function
        - x_offset: The offset from the centre of the boxplot to place the heads of the arrows, in x axis
        units (normally just 0-n for n boxplots). Values between around -0.15 and 0.15 seem to work well
        - x_loc: The x axis location of the boxplot to annotate. Usually just the number of the boxplot, counting
        from the left and starting at zero.
        text_offset_x: The x offset from the arrow head location to place the associated text, in 'figure points' units
        text_offset_y: The y offset from the arrow head location to place the associated text, in 'figure points' units
        """
        if annotate_params is None:
            annotate_params = dict(xytext=(text_offset_x, text_offset_y), textcoords='offset points', fontsize=30)

        plt.annotate(inputText, (x_loc + 1 + x_offset, bpdict['medians'][x_loc].get_ydata()[0]), **annotate_params)


    def boxplotData(self, dataInput, labelString, flagAI, evalAnatomy, outputDirBase, outputDir):
        """
        Create box plots for data
        """
        # Change place on row and column
        # Structures are after this aligned in the columns
        # Metric per patient is represented in the rows
        plotData=dataInput.set_index('Structure').transpose()
        # Check number of patients in the data 
        # (does not mean that all structures have same amount of data)
        self.checkNumberPatients(plotData, evalAnatomy)     
        # Plot the data 
        boxPlot_handle = plotData.plot.box(ylabel=labelString, grid='bool', rot=90, figsize=(40,30), color='royalblue', fontsize=20, legend=True, return_type='both') 
        fig = boxPlot_handle.ax.get_figure()
        # Set figure name 
        figName = 'Boxplot' + '_' + labelString + '_' + flagAI + '_' + evalAnatomy + '.png'
        boxplotPath = os.path.join(outputDirBase, outputDir, figName)
        plt.ylabel(labelString, size=30)

        # Get number of observations for each structure  
        nrObservations = plotData.notnull().sum().astype(int)
        # Convert to list
        nrObservations = nrObservations.values.tolist()
        # For each item in list (index corresponds to same Structure index) make a annotation above the median line
        for i, obs in enumerate(nrObservations):
            self.annotate_boxplot(str(obs), boxPlot_handle.lines, x_loc=i)

        plt.savefig(boxplotPath, dpi=300)
        plt.close(fig)
    



    def descriptiveStatistics(self, dataInput, labelString, flagAI, evalAnatomy, outputDirBase, outputDir):
        """
        Function for generating descriptive statistics
        """
        data=dataInput.set_index('Structure').transpose()
        # Get statistics
        descriptiveData=data.describe()
        # Check number of patients
        # (does not mean that all structures have same amount of data)
        self.checkNumberPatients(data, evalAnatomy)
        # Define file
        descriptiveFileName = 'Statistics'+ '_' + labelString + '_' + flagAI + '_' + evalAnatomy + '.csv'
        descriptivePath = os.path.join(outputDirBase, outputDir, descriptiveFileName)
        # Write out data to CSV file
        descriptiveData.to_csv(descriptivePath)

    def getVolumes(self,volume,labelString,flagAI,evalAnatomy,outputDirBase,outputDir):
        descriptiveFileName = 'Values'+ '_' + labelString + '_' + flagAI + '_' + evalAnatomy + '.csv'
        descriptivePath = os.path.join(outputDirBase, outputDir, descriptiveFileName)
        volume.to_csv(descriptivePath)
        