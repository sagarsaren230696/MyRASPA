
from typing import Iterable


class OutputDataExtract:
    def __init__(self,outputData:Iterable[str]) -> None:
        self.outputData = outputData
        

    def extractUptake(self,basis="Mass"):
        if basis == "Mass":
            uptakeStrMass = "Average loading absolute [milligram/gram framework]"
            uptakeDataStrMass = [s for s in self.outputData if uptakeStrMass in s][0]
            uptakeData = float(uptakeDataStrMass.split()[5])
        elif basis == "Volume":
            uptakeStrVol = "Average loading absolute [cm^3 (STP)/cm^3 framework]"
            uptakeDataStrVol = [s for s in self.outputData if uptakeStrVol in s][0]
            uptakeData = float(uptakeDataStrVol.split()[6])
        elif basis == "Mol/UC":
            uptakeStrMolPerUC = "Average loading excess [molecules/unit cell]"
            uptakeDataStrMolPerUC = [s for s in self.outputData if uptakeStrMolPerUC in s][0]
            uptakeData = float(uptakeDataStrMolPerUC.split()[5])
        return uptakeData

    def extractQst(self):
        qstStr = "Total enthalpy of adsorption"
        qstDataIndex = [i for i,s in enumerate(self.outputData) if qstStr in s][0]
        qstDataStr = self.outputData[qstDataIndex+9].split()[0]
        return abs(float(qstDataStr))