from asyncio import FastChildWatcher
from typing import Iterable
import numpy as np
import pandas as pd
from pyparsing import dictOf 
from FileHandler import FileHandler
from InputDataModify import InputDataModifier
from OutputDataExtract import OutputDataExtract
import subprocess as sp
import os

def inputFileAnalysis(inputFileName:str,pressureData:float):
    # Read simulation.input file
    inputFileObj = FileHandler(inputFileName)
    inputContents = inputFileObj.readFile()

    # Assign Pressure values
    inputModifierObj = InputDataModifier(inputContents)
    
    newPressureString, pressureLoc = inputModifierObj.modifyPressure([pressureData])
    inputContents[pressureLoc] = newPressureString

    # newTemperatureString, tempLoc = inputModifierObj.modifyTemperature(77)
    # inputContents[tempLoc] = newTemperatureString

    inputFileObj.writeFile(inputContents)

def runSimulation():
    currentDir = os.getcwd()
    os.chdir("../")
    homeDir = os.environ['HOME']
    os.environ["RASPA_DIR"] = f"{homeDir}/RASPA/simulations"
    os.environ["DYLD_LIBRARY_PATH"] = f"{homeDir}/RASPA/simulations/lib"
    os.environ["LD_LIBRARY_PATH"] = f"{homeDir}/RASPA/simulations/lib"
    sp.call([f"{homeDir}/RASPA/simulations/bin/simulate"])
    os.chdir(currentDir)

def outputFileAnalysis(outputDataStart:str,pressureData:float):
    uptakeDataMass = []
    uptakeDataVol = []
    uptakeDataMolPerUC = []
    qstData = []
    for pressure in [pressureData]:
        if pressure < 1e6:
            outputDataFileName = outputDataStart+f"{pressure}.data"
        else:
            outputDataFileName = outputDataStart+"{:.0e}.data".format(pressure)
        outputFileObj = FileHandler(outputDataFileName)
        outputData = outputFileObj.readFile()
        outputDataObj = OutputDataExtract(outputData)
        uptakeDataMass.append(outputDataObj.extractUptake("Mass",uptaketype="excess"))
        uptakeDataVol.append(outputDataObj.extractUptake("Volume",uptaketype="excess"))
        uptakeDataMolPerUC.append(outputDataObj.extractUptake("Mol/UC"))
        qstData.append(outputDataObj.extractQst())
        
    # print(uptakeDataMass)
    # print(uptakeDataVol)
    # print(uptakeDataMolPerUC)
    # print(qstData)
    finalList = [pressureData]+uptakeDataMass+uptakeDataVol+uptakeDataMolPerUC+qstData
    # print(finalList)
    directory = "OutputFiles"
    parent_dir = os.getcwd()
    path = os.path.join(parent_dir,directory)
    if os.path.isdir(path) == False:
        os.mkdir(path)
    if os.path.exists(os.path.join(path,"OutputData.csv")):
        df = pd.read_csv(os.path.join(path,"OutputData.csv"),index_col=False)
        df.loc[len(df.index)] = finalList
    else:
        headerStr = ["Pressure","uptakeMass","uptakeVol","uptakeMolperUC","qst"]
        finalList = [[val] for val in finalList]
        dictOfVals = dict(zip(headerStr,finalList))
        df = pd.DataFrame(dictOfVals)
    
    df.to_csv(os.path.join(path,"OutputData.csv"),index=False)


if __name__=="__main__":
    inputFileName = r"../simulation.input"
    outputFileStart = r"../Output/System_0/output_IRMOF-1_1.1.1_300.000000_"
    # pressureData = [10**i for i in range(1,7)]
    # pressureData = [2000]
    pressureData = np.linspace(10,60,6)*1e5
    for pressure in pressureData:
        inputFileAnalysis(inputFileName,pressure)
        runSimulation()
        outputFileAnalysis(outputFileStart,pressure)