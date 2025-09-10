from typing import Iterable
import numpy as np
import pandas as pd 
from FileHandler import FileHandler
from InputDataModify import InputDataModifier
from OutputDataExtract import OutputDataExtract


def inputFileAnalysis(inputFileName:str,pressureData:Iterable):
    # Read simulation.input file
    inputFileObj = FileHandler(inputFileName)
    inputContents = inputFileObj.readFile()

    # Assign Pressure values
    inputModifierObj = InputDataModifier(inputContents)
    
    newPressureString, pressureLoc = inputModifierObj.modifyPressure(pressureData)
    inputContents[pressureLoc] = newPressureString

    # newTemperatureString, tempLoc = inputModifierObj.modifyTemperature(77)
    # inputContents[tempLoc] = newTemperatureString

    inputFileObj.writeFile(inputContents)


def outputFileAnalysis(outputDataStart:str,pressureData:Iterable):
    uptakeDataMass = []
    uptakeDataVol = []
    uptakeDataMolPerUC = []
    qstData = []
    for pressure in pressureData:
        if pressure < 1e6:
            outputDataFileName = outputDataStart+f"{pressure}.data"
        else:
            outputDataFileName = outputDataStart+"{:.0e}.data".format(pressure)
        outputFileObj = FileHandler(outputDataFileName)
        outputData = outputFileObj.readFile()
        outputDataObj = OutputDataExtract(outputData)
        uptakeDataMass.append(outputDataObj.extractUptake("Mass"))
        uptakeDataVol.append(outputDataObj.extractUptake("Volume"))
        uptakeDataMolPerUC.append(outputDataObj.extractUptake("Mol/UC"))
        qstData.append(outputDataObj.extractQst())
        
    print(uptakeDataMass)
    print(uptakeDataVol)
    print(uptakeDataMolPerUC)
    print(qstData)

if __name__=="__main__":
    inputFileName = r"../simulation.input"
    outputFileStart = r"../Output/System_0/output_MFI_SI_2.2.2_300.000000_"
    pressureData = [10**i for i in range(1,7)]
    # inputFileAnalysis(inputFileName,pressureData)
    outputFileAnalysis(outputFileStart,pressureData)