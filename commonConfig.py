# Modules needed for this class
import os

class commonConfigClass():
    """
    Class describing the common configuration used in the project.
    Defines what configuration settings are used for each anatomy. 
    Folder names and output names of files are defined here. 
    base.workDir needs to be set according to setup.
    Anatomy.dataDir needs to be set according to setup.
    """

    def __init__ (self):
        """
        Init function
        """
        pass
    
    class baseConfig:
        """
        Empty class to define base configuration
        """
        pass

    class prostateConfig:
        """
        Empty class to define prostate configuration
        """
        pass

    class brainConfig:
        """
        Empty class to define brain configuration
        """
        pass

    class headAndNeckConfig:
        """
        Empty class to define HeadAndNeck configuration
        """
        pass

    class QAConfig:
        """
        Empty class to define QA configuration
        """
        pass


    # Get hostname of computer to adapt paths
    import socket
    compHostname = socket.gethostname()

    # Init base configuration class
    base = baseConfig()
    # Set attributes

    if compHostname == 'RS30103463': 
        base.workDir = os.path.join(r'D:\Dropbox\Christian\Jobb\AIDA\AIDA Clinical Evaluation Structures Workspace')
    else:
        #base.workDir = os.path.join(r'C:\Extended\AIDAClinicalEval')
        base.workDir = os.path.join(r'/mnt/md1/Jenny/AIDAClinicalEval')
    base.dataDirName = 'data'
    base.dataOutputDirName = 'Output'
    base.dataDir = os.path.join(base.workDir, base.dataDirName)
    base.dataOutputDir = os.path.join(base.workDir, base.dataOutputDirName)

    ### PROSTATE ###
    # Adaptation of AI model to MR-OPERA specific data (AIx_adapted)
    # Init prostate configuration class
    Prostate = prostateConfig()
    # Set attributes
    Prostate.name = 'Prostate' 
    # Prostate.dataDir = os.path.join(base.dataDir, Prostate.name)
    if compHostname == 'RS30103463': 
        Prostate.dataDir = os.path.join('D:\DataToAIDAClinical\Datasets\Prostate')
    else: 
        #Prostate.dataDir = os.path.join('C:\Extended\AIDAClinicalEval\Datasets\Prostate')
        Prostate.dataDir = os.path.join('/mnt/md1/Jenny/AIDAClinicalEval/Datasets/Prostate')
    Prostate.RTStructBase = 'Structs'
    Prostate.RTStructClinical = 'RTStruct_Clinical'
    Prostate.RTStructAI1 = 'RTStruct_AI1'
    Prostate.RTStructAI2 = 'RTStruct_AI2'
    Prostate.RTStructAI1_adapted = 'RTStruct_AI1_adapted' 
    Prostate.RTStructAI2_adapted = 'RTStruct_AI2_adapted'
    Prostate.CTName = 'CT'
    # Output of RT structure list
    Prostate.RTStructListClinical = 'ProstateRTStructListAllPat_Clinical.csv'
    Prostate.RTStructListAI1 = 'ProstateRTStructListAllPat_AI1.csv'
    Prostate.RTStructListAI2 = 'ProstateRTStructListAllPat_AI2.csv'
    Prostate.RTStructListAI1_adapted = 'ProstateRTStructListAllPat_AI1_adapted.csv'
    Prostate.RTStructListAI2_adapted = 'ProstateRTStructListAllPat_AI2_adapted.csv'
    # Output of quantitative results
    Prostate.RTStructResultsAI1 = 'ProstateResults_AI1.csv'
    Prostate.RTStructResultsAI2 = 'ProstateResults_AI2.csv'
    Prostate.RTStructResultsAI1_adapted = 'ProstateResults_AI1_adapted.csv'
    Prostate.RTStructResultsAI2_adapted = 'ProstateResults_AI2_adapted.csv'
    Prostate.QuantResults = 'Results'
    # Input CSV files for determining which structures to analyse after results have been produced
    Prostate.AnalyseStructuresAI1 = 'ProstateAnalyseStructs_AI1.csv'
    Prostate.AnalyseStructuresAI2 = 'ProstateAnalyseStructs_AI2.csv'
    Prostate.AnalyseStructuresAI1_adapted = 'ProstateAnalyseStructs_AI1_adapted.csv'
    Prostate.AnalyseStructuresAI2_adapted = 'ProstateAnalyseStructs_AI2_adapted.csv'


    ### BRAIN ###
    # Init brain configuration class
    Brain = brainConfig()
    # Set attributes
    Brain.name = 'Brain'
    Brain.dataDir = os.path.join(base.dataDir, Brain.name)
    # Brain.dataDir = os.path.join(base.dataDir, Brain.name)
    if compHostname == 'RS30103463': 
        Brain.dataDir = os.path.join('D:\DataToAIDAClinical\Datasets\Brain')
    else:
        #Brain.dataDir = os.path.join('C:\Extended\AIDAClinicalEval\Datasets\Brain')
       Brain.dataDir = os.path.join('/mnt/md1/Jenny/AIDAClinicalEval/Datasets/Brain')
    Brain.RTStructBase = 'Structs'
    Brain.RTStructClinical = 'RTStruct_Clinical'
    Brain.RTStructAI1 = 'RTStruct_AI1'
    Brain.RTStructAI2 = 'RTStruct_AI2'
    Brain.CTName= 'CT'
    Brain.QuantResults = 'Results'
    # Output of RT structure list
    Brain.RTStructListClinical = 'BrainRTStructListAllPat_Clinical.csv'
    Brain.RTStructListAI1 = 'BrainRTStructListAllPat_AI1.csv'
    Brain.RTStructListAI2 = 'BrainRTStructListAllPat_AI2.csv'
    # Output of quantitative results
    Brain.RTStructResultsAI1 = 'BrainResults_AI1.csv'
    Brain.RTStructResultsAI2 = 'BrainResults_AI2.csv'
    # Input CSV files for determining which structures to analyse after results have been produced
    Brain.AnalyseStructuresAI1 = 'BrainAnalyseStructs_AI1.csv'
    Brain.AnalyseStructuresAI2 = 'BrainAnalyseStructs_AI2.csv'


    ### HEAD AND NECK ###
    # Init HeadAndNeck configuration class
    HeadAndNeck = headAndNeckConfig()
    # Set attributes
    HeadAndNeck.name = 'HeadAndNeck'
    HeadAndNeck.dataDir = os.path.join(base.dataDir, HeadAndNeck.name)
    # HeadAndNeck.dataDir = os.path.join(base.dataDir, HeadAndNeck.name)
    if compHostname == 'RS30103463': 
        HeadAndNeck.dataDir = os.path.join('D:\DataToAIDAClinical\Datasets\HeadAndNeck')
    else: 
        #HeadAndNeck.dataDir = os.path.join('C:\Extended\AIDAClinicalEval\Datasets\HeadAndNeck')
        HeadAndNeck.dataDir = os.path.join('/mnt/md1/Jenny/AIDAClinicalEval/Datasets/HeadAndNeck')
    HeadAndNeck.RTStructBase = 'Structs'
    HeadAndNeck.RTStructClinical = 'RTStruct_Clinical'
    HeadAndNeck.RTStructAI1 = 'RTStruct_AI1'
    HeadAndNeck.RTStructAI2 = 'RTStruct_AI2'
    HeadAndNeck.CTName= 'CT'
    HeadAndNeck.QuantResults = 'Results'
    # Output of RT structure list
    HeadAndNeck.RTStructListClinical = 'HeadAndNeckRTStructListAllPat_Clinical.csv'
    HeadAndNeck.RTStructListAI1 = 'HeadAndNeckRTStructListAllPat_AI1.csv'
    HeadAndNeck.RTStructListAI2 = 'HeadAndNeckRTStructListAllPat_AI2.csv'
    # Output of quantitative results
    HeadAndNeck.RTStructResultsAI1 = 'HeadAndNeckResults_AI1.csv'
    HeadAndNeck.RTStructResultsAI2 = 'HeadAndNeckResults_AI2.csv'
    # Input CSV files for determining which structures to analyse after results have been produced
    HeadAndNeck.AnalyseStructuresAI1 = 'HeadAndNeckAnalyseStructs_AI1.csv'
    HeadAndNeck.AnalyseStructuresAI2 = 'HeadAndNeckAnalyseStructs_AI2.csv'


    # Init QA configuration class
    QA = QAConfig()
    # Set attributes
    QA.SimulationSize = 100

