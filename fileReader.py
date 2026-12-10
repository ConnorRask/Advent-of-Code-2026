class FileReader:
    @staticmethod
    def readFile(path):
        file = open(path, "r")

        content = file.read()

        file.close()

        return content

    @staticmethod
    def readLines(path):
        file = open(path, "r")

        content = file.readlines()

        file.close()

        return content