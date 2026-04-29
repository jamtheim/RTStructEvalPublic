import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

class plotDataClass:

    def __init__ (self):
        """
        Init function
        """
        pass
    
    def getResultsCsv(self,file):
        Data=pd.read_csv(file)
        names_OAR = pd.read_csv(file,engine='python', nrows=1).columns
        names_OAR = names_OAR[1:]       # Skip first colums as it is "Unnamed: o"
        Data= np.array(Data)        
        Data = Data[:,1:] 
        Data_mean = Data[5]         # Median (over all patients) in row 2
        count = Data[0]             # The number of patientes evaluated in row 1
        return list(names_OAR),Data_mean,count
    
    def getAverage(self,Data1,Data2):
        import statistics
        Average = [statistics.mean(k) for k in zip(Data1, Data2)]
        return Average


    def Plotmain(self,type_figures,DirOutClinical,anatomy,adapted):  
        
        showFigures = False
        metric = {'DICE':'Dice','Surface DICE':'SurfaceDiceTolerance','Hausdorff':'Hausdorff 95 (mm)','MSD':'AvgSurfaceDist','Surface Overlap':'SurfaceOverlapTolerance'}
        colors = ['r','b','g','r','b']
        marker = ['^','s','v','D','>','d']    
        plt.rcParams["figure.autolayout"] = True
        plt.xticks(rotation=90)
        fig = plt.figure(1)
        ax1 = plt.subplot(111)
        ax2 = ax1.twinx()
        filePath = os.path.join(DirOutClinical,'Results')
        i_metric = 0
        # Open all csv-files with metrics
        for key_metric in metric:
            if key_metric == 'MSD' or key_metric == 'Surface Overlap':              # Create average of GTtoPred and PredtoGT
                if key_metric == 'MSD':
                    unit = ' (mm)'
                else:
                    unit = ''
                if adapted:
                    file_AI1a = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_GTtoPred' + unit + '_AI1_adapted_' + anatomy + '.csv'))
                    file_AI1b = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_PredtoGT' + unit + '_AI1_adapted_' + anatomy + '.csv'))
                    file_AI2a = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_GTtoPred' + unit + '_AI2_adapted_' + anatomy + '.csv'))
                    file_AI2b = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_PredtoGT' + unit + '_AI2_adapted_' + anatomy + '.csv'))
                else:
                    file_AI1a = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_GTtoPred' + unit + '_AI1_' + anatomy + '.csv'))
                    file_AI1b = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_PredtoGT' + unit + '_AI1_' + anatomy + '.csv'))
                    file_AI2a = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_GTtoPred' + unit + '_AI2_' + anatomy + '.csv'))
                    file_AI2b = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_PredtoGT' + unit + '_AI2_' + anatomy + '.csv'))

                names_OAR_AI1a,Data_AI1a,count_AI1 = self.getResultsCsv(file_AI1a)
                names_OAR_AI1b,Data_AI1b,count_AI1 = self.getResultsCsv(file_AI1b)
                names_OAR_AI2a,Data_AI2a,count_AI2 = self.getResultsCsv(file_AI2a)
                names_OAR_AI2b,Data_AI2b,count_AI2 = self.getResultsCsv(file_AI2b)
                names_OAR_AI1 = names_OAR_AI1a.copy()           #identtical to AI1b
                names_OAR_AI2 = names_OAR_AI2a.copy()           #identtical to AI2b
                Data_AI1 = self.getAverage(Data_AI1a,Data_AI1b)  
                Data_AI2 = self.getAverage(Data_AI2a,Data_AI2b)               
                
            else:
                if adapted:
                    file_AI1 = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_AI1_adapted_' + anatomy + '.csv'))
                    file_AI2 = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_AI2_adapted_' + anatomy + '.csv')) 
                else:
                    file_AI1 = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_AI1_' + anatomy + '.csv'))
                    file_AI2 = os.path.join(filePath,''.join('Statistics_' + metric[key_metric] + '_AI2_' + anatomy + '.csv'))
                names_OAR_AI1,Data_AI1,count_AI1 = self.getResultsCsv(file_AI1)
                names_OAR_AI2,Data_AI2,count_AI2 = self.getResultsCsv(file_AI2)
            names_OAR = names_OAR_AI1.copy()
            for OAR_AI2 in names_OAR_AI2:
                if not OAR_AI2 in names_OAR:
                    names_OAR.append(OAR_AI2)
                
            i_data_all = 0
            Data_AI1_sorted = []
            Data_AI2_sorted = []
            for OAR in names_OAR:
                if OAR in names_OAR_AI1:
                    i_AI1 = names_OAR_AI1.index(OAR)
                    if key_metric == 'DICE':
                        Data_AI1_sorted.append(100*Data_AI1[i_AI1])                 # Make percent
                    elif key_metric == 'Surface DICE':
                        Data_AI1_sorted.append(100*Data_AI1[i_AI1])                 # Make percent
                    elif key_metric == 'Surface Overlap':
                        Data_AI1_sorted.append(100*Data_AI1[i_AI1])                 # Make percent
                    else:
                        Data_AI1_sorted.append(Data_AI1[i_AI1])  
                else:
                    Data_AI1_sorted.append(None)
                if OAR in names_OAR_AI2:
                    i_AI2 = names_OAR_AI2.index(OAR)
                    if not key_metric != 'DICE':
                        Data_AI2_sorted.append(100*Data_AI2[i_AI2])                 # Make percent
                    elif key_metric == 'Surface DICE':
                        Data_AI2_sorted.append(100*Data_AI2[i_AI2])                 # Make percent
                    elif key_metric == 'Surface Overlap':
                        Data_AI2_sorted.append(100*Data_AI2[i_AI2])                 # Make percent
                    else:
                        Data_AI2_sorted.append(Data_AI2[i_AI2])   
                else: 
                    Data_AI2_sorted.append(None)
                Data_all = []
                Data_all = [Data_AI1_sorted,Data_AI2_sorted]
                Data_all = np.array(Data_all)
                i_data_all += 1
            if type_figures == 'DSC_sDSC_HD':
                fig.subplots_adjust(bottom=0.38)
                if key_metric == 'DICE':
                    ax1.scatter(names_OAR,Data_all[0],marker=marker[0],facecolors = 'none',edgecolors =colors[i_metric],label ='DSC V1') 
                    ax1.scatter(names_OAR,Data_all[1],marker=marker[1],facecolors = 'none',edgecolors =colors[i_metric],label ='DSC V2')                  
                    ax1.set_ylabel('DSC/Surface DSC (%)')
                    ax1.legend(loc='lower center', bbox_to_anchor=(+0.0, -0.71), ncol=10)            
                elif key_metric == 'Surface DICE':     
                    ax1.scatter(names_OAR,Data_all[0],marker=marker[2],facecolors = 'none',edgecolors =colors[i_metric],label ='Surface DSC V1') 
                    ax1.scatter(names_OAR,Data_all[1],marker=marker[3],facecolors = 'none',edgecolors =colors[i_metric],label ='Surface DSC V2')                  
                    ax1.set_ylabel('DSC/Surface DSC (%)')
                    ax1.legend(loc='lower center', bbox_to_anchor=(+0.5, -0.71), ncol=10)
                elif key_metric == 'Hausdorff':
                    ax2.scatter(names_OAR,Data_all[0],marker=marker[4],facecolors = 'none',edgecolors =colors[i_metric],label ='HD95 V1') 
                    ax2.scatter(names_OAR,Data_all[1],marker=marker[5],facecolors = 'none',edgecolors =colors[i_metric],label ='HD95 V2') 
                    ax2.set_ylabel('HD95 (mm)')
                    ax2.legend(loc='lower center', bbox_to_anchor=(+0.5, -0.81), ncol=10)
            elif type_figures == 'MSD_sOverlap':
                fig.subplots_adjust(bottom=0.38) # CJG
                if key_metric == 'Surface Overlap':
                    ax1.scatter(names_OAR,Data_all[0],marker=marker[0],facecolors = 'none',edgecolors =colors[i_metric],label ='Surface overlap V1') 
                    ax1.scatter(names_OAR,Data_all[1],marker=marker[1],facecolors = 'none',edgecolors =colors[i_metric],label ='Surface overlap V2')                  
                    ax1.set_ylabel('Surface overlap (%)')
                    ax1.legend(loc='lower center', bbox_to_anchor=(+0.5, -0.71), ncol=10)
                elif key_metric == 'MSD':
                    ax2.scatter(names_OAR,Data_all[0],marker=marker[2],facecolors = 'none',edgecolors =colors[i_metric],label ='MSD V1') 
                    ax2.scatter(names_OAR,Data_all[1],marker=marker[3],facecolors = 'none',edgecolors =colors[i_metric],label ='MSD V2')                  
                    ax2.set_ylabel('MSD (mm)')
                    ax2.legend(loc='lower center', bbox_to_anchor=(+0.5, -0.81), ncol=10)
            #ax1.set_title('H&N treatment site')
            #ax1.set_title('Pelvic treatment site')
            ax1.set_title(anatomy + ' treatment site')
            ax1.set_xticklabels(labels=names_OAR,rotation=90)
                
            # Save csv with summary data
            sumData = [names_OAR,Data_all[0].tolist(),Data_all[1].tolist()]
            if adapted:
                sumFile = key_metric + '_adapted_' + anatomy + '.csv'
            else:
                sumFile = key_metric + '_' + anatomy +'.csv'
            np.savetxt(os.path.join(filePath,sumFile),sumData,fmt = '% s',delimiter = ',')
            i_metric += 1
        count_AI1_sorted = []
        count_AI2_sorted = []
        for item in count_AI1:
            count_AI1_sorted.append(item)
        for item in count_AI2:
            count_AI2_sorted.append(item)
        if adapted:
            sumFile_count = 'Counts_adapted_' + anatomy + '.csv'
        else:
            sumFile_count = 'Counts_' + anatomy + '.csv'
        writeData = [names_OAR_AI1,count_AI1_sorted,names_OAR_AI2,count_AI2_sorted]
        df = pd.DataFrame(data=writeData)
        df.to_csv(os.path.join(filePath,sumFile_count), mode='w', index=False, header=False)      
                
        # Save png with summary data
        if type_figures == 'DSC_sDSC_HD': 
            if adapted:
                figName = 'Scatterplot_DSC_sDSC_HD_adapted_' + anatomy + '.tif'
            else: 
                figName = 'Scatterplot_DSC_sDSC_HD_' + anatomy + '.tif'
                #figName = 'Scatterplot_DSC' + anatomy + '.tif'
        elif type_figures == 'MSD_sOverlap':
            if adapted:
                figName = 'Scatterplot_MSD_sOverlap_adapted_' + anatomy + '.tif' 
            else:
                figName = 'Scatterplot_MSD_sOverlap_' + anatomy + '.tif'
        plt.savefig(os.path.join(filePath,figName),dpi=300)
        plt.close()
        if showFigures:
            plt.show()

    def findMetricValue(self,prefix,DirOutClinical,metric,low,high):
        index_average = [3,4,8,9]                   # On these indexes the average needs to be calculated
        data_pathway = os.path.join(DirOutClinical,'Results')
        for file in os.listdir(data_pathway): 
            if file[0:3] == prefix:
                filepath = os.path.join(data_pathway,file)
                data = pd.read_csv(filepath, header=None, sep='\t')
                data = data[0].str.translate({ord(i): None for i in '\"()'})
                data = data.str.replace('CTVN-L-54,4','CTVN-L-54.4')                   # Error in CTV-name for ARTSCAN3_047
                data = data.str.split(',')
                metrics_all = data[0]
                # Put all item into new matrix, and average GTtoPred and PredtoGT
                index_row = 0
                OARdata = []
                for row in data:
                    if not index_row == 0:
                        OARdata_row = []
                        average1 = []
                        average2 = []
                        index_data = 0
                        for item in row:
                            if item:
                                if index_data == index_average[0] or index_data == index_average[1]:           # AvgSurfDist
                                    average1.append(item)
                                    if index_data == index_average[1]:
                                        item = (float(average1[0])+float(average1[1]))/2                      # average of GTtoPred and PredtoGT
                                elif index_data == index_average[2] or index_data == index_average[3]:         # SurfaceOverlapTolerance
                                    average2.append(item)
                                    if index_data == index_average[3]:
                                        item = (float(average2[0])+float(average2[1]))/2                    # average of GTtoPred and PredtoGT
                                if not index_data == index_average[0] and not index_data == index_average[2]:
                                    OARdata_row.append(item)
                                index_data += 1
                            else:
                                OARdata_row.append(item)
                        OARdata.append(OARdata_row)
                    index_row += 1                  
                # Find out the index of current metric
                i_metric = 0
                for m in metrics_all:
                    if metric == m:
                        index_metric = i_metric               
                    i_metric += 1
                # Extract data for that metric    
                data_metric = []
                OARnames = []
                for row in OARdata:
                    i_col = 0
                    for col in row:
                        if i_col == 0:                # OAR names
                            OARnames.append(col)
                        if i_col == index_metric:
                            data_metric.append(col)
                        i_col += 1
                # Find values lower or higher than the above given tolerances
                prev_value = []
                for value in data_metric:
                    if value:
                        if float(value) < low and value != prev_value:                  # In case two values are identical
                            OARindex = [i for i, x in enumerate(data_metric) if x == value]
                            if len(OARindex) > 1:                                       # In case two values are identical
                                for i in OARindex:
                                    print('LOW: ' + file + ' ' + metric + ' for ' + OARnames[i] + ' : ' + str(value))
                            else:
                                print('LOW: ' + file + ' ' + metric + ' for ' + OARnames[OARindex[0]] + ' : ' + str(value))
                                    
                        if float(value) > high:
                            if OARnames[data_metric.index(value)] != "BODY" and "CTV" not in OARnames[data_metric.index(value)] and "Art" not in OARnames[data_metric.index(value)] and "adapted" not in file:
                                print('HIGH: ' + file + ' ' + metric + ' for ' + OARnames[data_metric.index(value)] + ' : ' + str(value))
                        prev_value = value

