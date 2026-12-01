class FileReader:
    @staticmethod
    def readFile(path):
        file = open(path, "r")

        content = file.read()

        file.close()

        return content