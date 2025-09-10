from typing import Iterable
import numpy as np
import pandas as pd

class InputDataModifier:
    def __init__(self,inputData:Iterable[str]) -> None:
        self.inputData = inputData
    
    def modifyPressure(self,newPressureData:Iterable):
        for count,input in enumerate(self.inputData):
            if "ExternalPressure" in input:
                pressureLoc = count

        newPressureString = ["ExternalPressure"]
        pDataStr = [str(pData) for pData in newPressureData]
        newPressureString = newPressureString + pDataStr
        newPressureString.append('\n')
        newPressureString = ' '.join(newPressureString)
        return [newPressureString,pressureLoc]

    def modifyTemperature(self,newTemp:float):
        for count,input in enumerate(self.inputData):
            if "ExternalTemperature" in input:
                tempLoc = count
            
        newTemperatureString = ["ExternalTemperature"]
        tDataStr = [str(newTemp)]
        newTemperatureString = newTemperatureString + tDataStr
        newTemperatureString.append('\n')
        newTemperatureString = ' '.join(newTemperatureString)
        return [newTemperatureString,tempLoc]

    def modifyMolecule(self,newMolecule:str):
        for count,input in enumerate(self.inputData):
            if "Component 0 MoleculeName" in input:
                molLoc = count
            
        newMoleculeString = "Component 0 MoleculeName             "+newMolecule+"\n"
        return [newMoleculeString,molLoc]