from typing import Iterable


class FileHandler:
    def __init__(self,fileName:str) -> None:
        self.fileName = fileName

    def readFile(self) -> Iterable[str]:
        with open(self.fileName) as f:
            inputContents = f.readlines()
        return inputContents

    def writeFile(self,newData:Iterable[str]):
        with open(self.fileName,"w") as f:
            f.writelines(newData)