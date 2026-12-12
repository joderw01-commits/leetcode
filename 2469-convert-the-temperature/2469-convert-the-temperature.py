class Solution(object):
    def convertTemperature(self, celsius):
        """
        :type celsius: float
        :rtype: List[float]
        """
        faren = celsius*1.80+32.00
        kelvin = celsius+273.15

        result=[]
        result.append(kelvin)
        result.append(faren)

        return result
        