from typing import Iterable
import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
from FileHandler import FileHandler
from InputDataModify import InputDataModifier
from OutputDataExtract import OutputDataExtract


def inputFileAnalysis(inputFileName:str,pressureData:Iterable,tempData:float=300.0,molName:str="Methane"):
    # Read simulation.input file
    inputFileObj = FileHandler(inputFileName)
    inputContents = inputFileObj.readFile()

    # Assign Pressure values
    inputModifierObj = InputDataModifier(inputContents)
    
    newPressureString, pressureLoc = inputModifierObj.modifyPressure(pressureData)
    inputContents[pressureLoc] = newPressureString

    newTemperatureString, tempLoc = inputModifierObj.modifyTemperature(tempData)
    inputContents[tempLoc] = newTemperatureString

    newMoleculeString, molLoc = inputModifierObj.modifyMolecule(molName)
    inputContents[molLoc] = newMoleculeString

    inputFileObj.writeFile(inputContents)


def outputFileAnalysis(outputDataStart:str,pressureData:Iterable):
    # uptakeDataMass = []
    # uptakeDataVol = []
    uptakeDataMolPerUC = []
    qstData = []
    for pressure in pressureData:
        if pressure < 1e6:
            if pressure >= 1:
                outputDataFileName = outputDataStart+"{:.0f}.data".format(pressure)
            else:
                outputDataFileName = outputDataStart+f"{pressure}.data"
        else:
            outputDataFileName = outputDataStart+"{:.0e}.data".format(pressure)
        outputFileObj = FileHandler(outputDataFileName)
        outputData = outputFileObj.readFile()
        outputDataObj = OutputDataExtract(outputData)
        # uptakeDataMass.append(outputDataObj.extractUptake("Mass"))
        # uptakeDataVol.append(outputDataObj.extractUptake("Volume"))
        uptakeDataMolPerUC.append(outputDataObj.extractUptake("Mol/UC"))
        qstData.append(outputDataObj.extractQst())
        
    # print(uptakeDataMass)
    # print(uptakeDataVol)
    print(uptakeDataMolPerUC)
    print(qstData)
    fig, ax = plt.subplots()
    ax.scatter(pressureData,uptakeDataMolPerUC,s=80,marker='^',c='r')
    ax.set_xlabel("Pressure (Pa)")
    ax.set_ylabel("Uptake (mol/uc)")
    ax.set_xscale("log")
    plt.show()


if __name__=="__main__":
    inputFileName = r"../simulation.input"
    pressureData = [10**i for i in np.arange(-1,5,1,dtype=float)]
    # pressureData = [10**i for i in np.arange(1,5,1,dtype=float)]
    tempData = 77
    outputFileStart = r"../Output/System_0/output_MFI_SI_2.2.2_{:.6f}_".format(tempData)

    # inputFileAnalysis(inputFileName,pressureData,tempData,molName="argon")
    outputFileAnalysis(outputFileStart,pressureData)